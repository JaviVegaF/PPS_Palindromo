#FJaviVF
"""
clases.py
Clase que analiza las frases del usuario y lleva la cuenta de los resultados.

Autor. Francisco Javier Vega Franco
Última modificación. 02/12/2026
"""
from app.modulo1.funciones import esPalindromo, limpiarCadena


class AnalizadorPalindromos:
    """Analiza frases, devuelve el mensaje para el usuario y lleva la cuenta."""

    def __init__(self):
        """Empieza con los contadores a cero."""
        self.analizadas = 0
        self.palindromas = 0

    def analizar(self, frase):
        """Devuelve el mensaje que se muestra al usuario para una frase."""
        # Las frases sin letras ni números no se cuentan como analizadas
        if limpiarCadena(frase) == "":
            return "La frase no contiene letras ni números."
        self.analizadas += 1
        if esPalindromo(frase):
            self.palindromas += 1
            return "La frase es palíndroma."
        return "La frase no es palíndroma."

    def resumen(self):
        """Devuelve el resumen que se muestra al terminar el programa."""
        return f"Frases analizadas: {self.analizadas}. Palíndromas: {self.palindromas}."
