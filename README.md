#FJaviVF

# PPS_Palindromo

Actividad de Evaluación sobre Testing en Python 3, del módulo **Puesta en Producción Segura**.

El programa `charfun.py` pide frases al usuario hasta que escribe `salir`, y para cada una dice si es
**palíndroma**: si se lee igual en los dos sentidos una vez quitados los espacios, los signos, las
tildes y las diéresis, y sin distinguir mayúsculas de minúsculas.

## Estructura

```
PPS_Palindromo/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── charfun.py              # programa corregido (bucle hasta "salir")
│   ├── modulo1/
│   │   ├── __init__.py
│   │   └── funciones.py        # esPalindromo() y limpiarCadena()
│   └── modulo2/
│       ├── __init__.py
│       └── clases.py           # AnalizadorPalindromos
├── tests/
│   ├── __init__.py
│   └── test_modulo1.py         # pruebas con unittest
├── original/
│   ├── __init__.py
│   └── funcion_original.py     # función original, sin corregir
├── .venv/
├── .gitignore
├── requirements.txt
├── README.md
└── LICENSE
```

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt   # no hay dependencias externas
```

## Uso (desde la raíz del proyecto)

```bash
python -m app.main
```

## Tests

```bash
python -m unittest discover -s tests -v                     # función corregida
PROBAR_ORIGINAL=1 python -m unittest discover -s tests -v   # función original
```

## Fallos encontrados en el charfun.py original y su corrección

| Fallo | Corrección |
|---|---|
| No quitaba tildes ni diéresis: «Dábale arroz a la zorra el abad» daba que no era palíndroma | Se separa cada letra de su tilde con `unicodedata` y se descarta la tilde. La ñ se conserva |
| Una cadena vacía, con solo espacios o con solo signos daba que sí era palíndroma | Si no queda ninguna letra ni número, devuelve `False` |
| Aceptaba listas, tuplas y diccionarios, y con `b"aba"` fallaba con `AttributeError` | Si no recibe un `str`, lanza `TypeError` |
| Solo preguntaba una vez | El programa repite la pregunta hasta que el usuario escribe `salir` |
| No reconocía `salir` con espacios alrededor y se cerraba con error al pulsar Ctrl + C o Ctrl + D | Se quitan los espacios antes de comparar y se capturan `EOFError` y `KeyboardInterrupt` |
| El código se ejecutaba al importarlo, así que no se podía probar | El programa está en una función `main()` protegida con `if __name__ == "__main__"` |
