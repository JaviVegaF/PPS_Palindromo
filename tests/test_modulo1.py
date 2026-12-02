#FJaviVF
"""
test_modulo1.py
Pruebas unitarias de la función esPalindromo y del programa charfun.

Ejecutar desde la raíz del proyecto:
    python -m unittest discover -s tests -v
Para probar la función original, sin corregir:
    PROBAR_ORIGINAL=1 python -m unittest discover -s tests -v

Autor. Francisco Javier Vega Franco
Última modificación. 02/12/2026
"""
import io
import os
import unittest
from unittest.mock import patch

# Permite elegir qué función se prueba: la original o la corregida
if os.environ.get("PROBAR_ORIGINAL") == "1":
    from original.funcion_original import esPalindromo
else:
    from app.modulo1.funciones import esPalindromo

from app import charfun


class TestEsPalindromo(unittest.TestCase):
    """
    Pruebas de esPalindromo. Cada lista contiene pares (entrada, resultado
    esperado): para añadir una prueba basta con añadir una tupla a la lista.
    """

    PALINDROMOS = [
        ("ana", True),
        ("a", True),
        ("oso", True),
        ("reconocer", True),
        ("Anita lava la tina", True),
        ("A man, a plan, a canal: Panama", True),
        ("12321", True),
        ("Ana 121 ana", True),
    ]

    NO_PALINDROMOS = [
        ("hola", False),
        ("python", False),
        ("ab", False),
        ("12345", False),
        ("palíndromo", False),
    ]

    MAYUSCULAS = [
        ("ANA", True),
        ("Reconocer", True),
        ("rEcOnOcEr", True),
    ]

    ESPACIOS_Y_SIGNOS = [
        ("  ana  ", True),
        ("a n a", True),
        ("¡Ana!", True),
        ("¿Oso?", True),
        ("a-n-a", True),
        ("ana\n", True),
        ("\tana\t", True),
        ("ana 😀", True),
    ]

    TILDES_Y_DIERESIS = [
        ("Dábale arroz a la zorra el abad", True),
        ("Sé verlas al revés", True),
        ("Isaac no ronca así", True),
        ("Amó la paloma", True),
        ("Átale, demoníaco Caín, o me delata", True),
        ("güeüg", True),
        ("ÁNA", True),
        ("a\u0301na", True),         # á escrita como a + tilde suelta
    ]

    LETRA_EÑE = [
        ("ñuñ", True),
        ("Ñuñ", True),
        ("ñun", False),               # la ñ no es una n
        ("n\u0303un\u0303", True),    # ñ escrita como n + virgulilla suelta
    ]

    SIN_LETRAS = [
        ("", False),
        (" ", False),
        ("     ", False),
        ("!!!", False),
        ("¿?¡!.,;:", False),
        ("\n\t", False),
    ]

    # Entradas que no son texto: deben provocar TypeError
    TIPOS_NO_VALIDOS = [None, 121, 12.21, True, ["a", "b", "a"], ("a",), {"a": 1}, b"aba"]

    def comprobarCasos(self, casos):
        """Comprueba con assertEqual cada caso de la lista que recibe."""
        # subTest muestra qué caso falla y sigue probando los demás
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada):
                self.assertEqual(esPalindromo(entrada), esperado)

    def test_palindromos(self):
        self.comprobarCasos(self.PALINDROMOS)

    def test_no_palindromos(self):
        self.comprobarCasos(self.NO_PALINDROMOS)

    def test_mayusculas_y_minusculas(self):
        self.comprobarCasos(self.MAYUSCULAS)

    def test_espacios_y_signos(self):
        self.comprobarCasos(self.ESPACIOS_Y_SIGNOS)

    def test_tildes_y_dieresis(self):
        self.comprobarCasos(self.TILDES_Y_DIERESIS)

    def test_letra_ene(self):
        self.comprobarCasos(self.LETRA_EÑE)

    def test_cadenas_sin_letras(self):
        self.comprobarCasos(self.SIN_LETRAS)

    def test_tipos_no_validos(self):
        """La función debe controlar el error si no recibe una cadena."""
        for entrada in self.TIPOS_NO_VALIDOS:
            with self.subTest(entrada=entrada):
                with self.assertRaises(TypeError):
                    esPalindromo(entrada)

    def test_cadena_muy_larga(self):
        """Funciona con una frase de 200.000 caracteres."""
        mitad = "abcdefghij" * 10000
        self.assertEqual(esPalindromo(mitad + mitad[::-1]), True)
        self.assertEqual(esPalindromo(mitad + "x" + mitad), False)

    def test_devuelve_booleano(self):
        self.assertIsInstance(esPalindromo("ana"), bool)
        self.assertIsInstance(esPalindromo("hola"), bool)


class TestPrograma(unittest.TestCase):
    """Pruebas del programa completo: se simula lo que escribe el usuario."""

    def ejecutar(self, entradas):
        """Ejecuta charfun con las entradas indicadas y devuelve lo que muestra."""
        # patch sustituye input() por la lista de entradas y guarda lo que se imprime
        with patch("builtins.input", side_effect=entradas), patch("sys.stdout", new_callable=io.StringIO) as salida:
            charfun.main()
        return salida.getvalue()

    def test_pregunta_varias_veces(self):
        salida = self.ejecutar(["ana", "hola", "salir"])
        self.assertEqual(salida.count("La frase es palíndroma."), 1)
        self.assertEqual(salida.count("La frase no es palíndroma."), 1)
        self.assertIn("Programa finalizado.", salida)

    def test_salir_en_cualquier_formato(self):
        for palabra in ["salir", "SALIR", "Salir", "  salir  "]:
            with self.subTest(palabra=palabra):
                self.assertIn("Programa finalizado.", self.ejecutar([palabra]))

    def test_frase_sin_letras(self):
        self.assertIn("no contiene letras ni números", self.ejecutar(["", "salir"]))

    def test_ctrl_d_y_ctrl_c(self):
        for error in [EOFError, KeyboardInterrupt]:
            with self.subTest(error=error.__name__):
                self.assertIn("Programa finalizado.", self.ejecutar([error()]))


if __name__ == "__main__":
    unittest.main()
