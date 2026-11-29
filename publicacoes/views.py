from urllib import request

from django.shortcuts import Http404, get_object_or_404
from django.shortcuts import get_object_ot_404, redirect, render 

from .forms import PublicacaoForm
from .models import Publicacao


def home(request):
    posts = Publicacao.objects.all()
    return render(request, "publicacoes/home.html", {"posts": posts})
def detalhe(request, pk):
    post = get_object_or_404(Publicacao, pk=pk)
    return render(request, "publicacoes/detalhe.html", {"post": post})


def pagina_camada(requesta, numero):
    if numero not in (1,2,3,4):
        raise Http404("Camada inexistente")
    return render(request, f"camadas/camada{numero}.html")    

# ---------- Painel de publicações (sem login por enquanto) ---------
# Para proteger depois: coloque @login_required antes de cada função


def painel(request):
    posts = Publicacao.objects.all()
    return render(request, "publicacoes/painel.html", {"posts": posts})
def nova(request):
    form = PublicacaoForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect("painel")
    return render(
        request,
        "publicacoes/form.html",
        {"form": form, "titulo_pagina": "Nova publicação"},
    )
def editar(request, pk):
    post = get_object_or_404(Publicacao, pk=pk)
    form = PublicacaoForm(
        request.POST or None, request.FILES or None, instance=post
    )
    if form.is_valid():
        form.save()
        return redirect("painel")
    return render(
        request,
        "publicacoes/form.html",
        {"form": form, "titulo_pagina": "Editar publicação"},
    )
def excluir(request, pk):
    post = get_object_or_404(Publicacao, pk=pk)
    if request.method == "POST":
        post.delete()
        return redirect("painel")
    return render(request, "publicacoes/excluir.html", {"post": post})