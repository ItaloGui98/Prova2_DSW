from django import forms

from .models import Integrante, Projeto
from django.core.exceptions import ValidationError

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ['titulo', 'resumo', 'area', 'orientador', 'coorientador', 'banner']

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        if titulo.isupper():
            raise ValidationError('O título não pode ser escrito todo em letras maiúsculas.')
        return titulo

IntegranteFormSet = forms.inlineformset_factory(
    Projeto,
    Integrante,
    fields=['nome', 'matricula'],
    extra=2,
    min_num=1,
    validate_min=True,
)
