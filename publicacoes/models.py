import html

import nh3
from django.db import models
from django.urls import reverse 
from django.utils.html import strip_tags
from django.utils.text import Truncator 
from tinymce.models import HTMLField 

# tags que irão aparecer ao salvar a publicação.
# isso evita quje alguém cole <scripts> ou alguns codigos maliciosos no editor

TAGS_PERMITIDAS = {
    "p", "br", "strong", "b", "em", "i", "u", "h2", "h3", "ul", "ol",
    "li", "a", "blockquote", "hr",
}
ATRIBUTOS_PERMITIDOS = {"a": {"href", "title"}}

class Publicacao(models.Model):
    titulo = models.CharField("Titulo", max_length=200)
    corpo = HTMLField("Texto da Publicação")
    imagem = models.ImageField(
        "Imagem da Capa", upload_to="publicacoes/", blank=True
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        odering = ["-criado_em"] #postagens mais novas criadas
        verbose_name = "publicação"
        verbose_name_plural = "publicações"

def __str__(self):
    return self.titulo

def save(self, *args, **kwargs):
    self.corpo = nh3.clean(
        self.corpo,
        tags=TAGS_PERMITIDAS,
        attributes=ATRIBUTOS_PERMITIDOS,
    )
    super().save(*args, **kwargs)
def get_absolute_url(self):
    return reverse("detalhe", args=[self.pk])

@property
def resumo(self):
    """Texto Curto (45 palavras) usado no card da pagina inicial"""
    texto = html.unescape(strip_tags(self.corpo))
    return Truncator(texto).words(45)
