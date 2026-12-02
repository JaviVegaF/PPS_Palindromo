#FJaviVF
"""
charfun.py
Programa que determina si una cadena proporcionada por el usuario es
palíndroma. Se pregunta por teclado tantas veces como quiera el usuario
hasta que escriba la palabra salir.

Autor original. Gregorio Coronado Morón (21/11/2024)
Modificado por. Francisco Javier Vega Franco
Última modificación. 02/12/2026
"""
from app.modulo2.clases import AnalizadorPalindromos

PALABRA_SALIDA = "salir"


def main():
    """Pide frases al usuario hasta que escribe salir y muestra un resumen."""
    analizador = AnalizadorPalindromos()
    while True:
        try:
            frase = input(f"Introduce una frase (o escribe '{PALABRA_SALIDA}' para terminar): ")
        # Ctrl + D o Ctrl + C: se termina de forma ordenada, sin mostrar error
        except (EOFError, KeyboardInterrupt):
            print()
            break
        # Se acepta "salir" en mayúsculas o con espacios alrededor
        if frase.strip().lower() == PALABRA_SALIDA:
            break
        print(analizador.analizar(frase))

    print(analizador.resumen())
    print("Programa finalizado.")


# Solo se ejecuta al lanzar el fichero, no al importarlo desde los tests
if __name__ == "__main__":
    main()
