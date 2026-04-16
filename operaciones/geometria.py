# Autores: Christine Jordan, Jaime Magallón y Alvaro Martinez
# Fecha: 04/14/2026
# Versión: 1.0

"""
Módulo de cálculos geométricos.
Contiene funciones para calcular áreas y perímetros de figuras básicas.
"""

import math


def area_circulo(radio):
    """
    Calcula el área de un círculo.

    Parámetros:
    radio (int/float): Radio del círculo

    Retorna:
    float o str: Área del círculo o mensaje de error si el radio es negativo
    """
    if radio < 0:
        return "Error: El radio no puede ser negativo"
    return math.pi * radio ** 2


def perimetro_circulo(radio):
    """
    Calcula el perímetro (circunferencia) de un círculo.

    Parámetros:
    radio (int/float): Radio del círculo

    Retorna:
    float o str: Perímetro del círculo o mensaje de error si el radio es negativo
    """
    if radio < 0:
        return "Error: El radio no puede ser negativo"
    return 2 * math.pi * radio


def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.

    Parámetros:
    base (int/float): Base del rectángulo
    altura (int/float): Altura del rectángulo

    Retorna:
    int/float o str: Área del rectángulo o mensaje de error si hay valores negativos
    """
    if base < 0 or altura < 0:
        return "Error: Valores negativos no permitidos"
    return base * altura


def perimetro_rectangulo(base, altura):
    """
    Calcula el perímetro de un rectángulo.

    Parámetros:
    base (int/float): Base del rectángulo
    altura (int/float): Altura del rectángulo

    Retorna:
    int/float o str: Perímetro del rectángulo o mensaje de error si hay valores negativos
    """
    if base < 0 or altura < 0:
        return "Error: Valores negativos no permitidos"
    return 2 * (base + altura)