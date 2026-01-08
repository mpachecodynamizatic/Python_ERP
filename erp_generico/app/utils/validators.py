import re
from wtforms.validators import ValidationError


def validar_cif_nif(valor):
    """
    Valida formato básico de CIF/NIF español
    Esta es una validación simple, se puede mejorar con algoritmos más complejos
    """
    if not valor:
        return False
    
    # Eliminar espacios y guiones
    valor = valor.upper().replace(' ', '').replace('-', '')
    
    # CIF: Letra + 8 números
    # NIF: 8 números + Letra
    # NIE: X/Y/Z + 7 números + Letra
    
    patron_nif = r'^\d{8}[A-Z]$'
    patron_cif = r'^[A-Z]\d{7}[A-Z0-9]$'
    patron_nie = r'^[XYZ]\d{7}[A-Z]$'
    
    return bool(re.match(patron_nif, valor) or 
                re.match(patron_cif, valor) or 
                re.match(patron_nie, valor))


class CifNifValidator:
    """Validador de CIF/NIF para WTForms"""
    
    def __init__(self, message=None):
        if not message:
            message = 'CIF/NIF inválido'
        self.message = message
    
    def __call__(self, form, field):
        if not validar_cif_nif(field.data):
            raise ValidationError(self.message)
