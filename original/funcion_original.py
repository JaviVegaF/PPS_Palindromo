#FJaviVF
"""
funcion_original.py
Función esPalindromo ORIGINAL de charfun.py, copiada sin cambios.
Solo se usa para demostrar que no pasaba los tests:
    PROBAR_ORIGINAL=1 python -m unittest discover -s tests -v

Autor. Gregorio Coronado Morón (21/11/2024)
"""
import unicodedata


def esPalindromo(cadena):
    """
    Función que verifica si una cadena es palíndroma.
    Ignora espacios, mayúsculas y tildes.
    """
    # Convertir la cadena a minúsculas y eliminar caracteres no alfabéticos
    cadena_limpia = ''.join(char.lower() for char in cadena if char.isalnum())
    # Comparar la cadena limpia con su reverso
    return cadena_limpia == cadena_limpia[::-1]
