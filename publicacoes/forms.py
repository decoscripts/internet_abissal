from django import forms 
from .models import Publicacao 

class PublicacaoForm(forms.ModelForm):
    class Meta:
        model = Publicacao
        fields = ["titulo", "corpo", "imagem"]