from django.core.exceptions import ValidationError

def validar_minimo_palavras(value):
    palavras = value.split()
    if len(palavras) < 20:
        raise ValidationError('O campo deve conter pelo menos 20 palavras.')

def validar_tamanho_arquivo(arquivo):
    limite = 10 * 1024 * 1024

    if arquivo.size > limite:
        raise ValidationError(
            'O tamanho da capa não pode ultrapassar 10 MB.'
        )