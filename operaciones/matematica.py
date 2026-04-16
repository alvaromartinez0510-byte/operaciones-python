# Autores: Christine Jordan, Jaime Magallón y Alvaro Martinez
# Fecha: 04/14/2026
# Versión: 1.0

"""
Módulo de operaciones matemáticas básicas.
Contiene funciones para realizar cálculos aritméticos simples.
"""

def suma(a, b):
    """
    Calcula la suma de dos números.

    Parámetros:
    a (int/float): Primer número
    b (int/float): Segundo número

    Retorna:
    int/float: Resultado de la suma
    """
    return a + b


def resta(a, b):
    """
    Calcula la resta de dos números.

    Parámetros:
    a (int/float): Primer número
    b (int/float): Segundo número

    Retorna:
    int/float: Resultado de la resta
    """
    return a - b


def multiplicacion(a, b):
    """
    Calcula la multiplicación de dos números.

    Parámetros:
    a (int/float): Primer número
    b (int/float): Segundo número

    Retorna:
    int/float: Resultado de la multiplicación
    """
    return a * b


def division(a, b):
    """
    Calcula la división de dos números.

    Parámetros:
    a (int/float): Dividendo
    b (int/float): Divisor

    Retorna:
    float o str: Resultado de la división o mensaje de error si se divide entre cero
    """
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: No se puede dividir entre cero"