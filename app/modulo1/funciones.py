#FJaviVF
"""
funciones.py
Funciones para comprobar si una frase es palíndroma.

Autor original. Gregorio Coronado Morón (charfun.py, 21/11/2024)
Modificado por. Francisco Javier Vega Franco
Última modificación. 02/12/2026
Dependencias. unicodedata (incluida en Python)
"""
import unicodedata


def limpiarCadena(cadena):
    """
    Devuelve la cadena en minúsculas y solo con letras y números:
    sin espacios, sin signos de puntuación y sin tildes ni diéresis.
    """
    # NFC junta una "n" y una virgulilla sueltas en una sola "ñ"
    cadena = unicodedata.normalize("NFC", cadena).casefold()

    letras = []
    for caracter in cadena:
        # La ñ es una letra distinta de la n en español, así que se conserva
        if caracter == "ñ":
            letras.append(caracter)
            continue
        # NFD separa la letra de su tilde (á -> a + ´); la tilde no es
        # alfanumérica, así que se descarta y se queda solo la letra
        for parte in unicodedata.normalize("NFD", caracter):
            if parte.isalnum():
                letras.append(parte)
    return "".join(letras)


def esPalindromo(cadena):
    """
    Devuelve True si la cadena es palíndroma y False si no lo es.
    Si la cadena no tiene ninguna letra ni número, devuelve False.
    Lanza TypeError si no recibe una cadena de texto (str).
    """
    # Se prepara la función para "lo peor": solo se aceptan cadenas
    if not isinstance(cadena, str):
        raise TypeError(f"esPalindromo espera una cadena (str), no {type(cadena).__name__}")

    cadena_limpia = limpiarCadena(cadena)
    # Una cadena vacía o con solo espacios o signos no es una frase palíndroma
    if cadena_limpia == "":
        return False
    # Se compara la cadena limpia con su reverso
    return cadena_limpia == cadena_limpia[::-1]
