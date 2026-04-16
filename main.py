# Autores: Christine Jordan, Jaime Magallón y Alvaro Martinez
#Fecha: 04/14/2026
#Versión: 1.0

"""
Programa principal.

Este archivo utiliza los módulos del paquete 'operaciones'
para ejecutar diferentes cálculos matemáticos y geométricos,
haciendo uso de namespaces para organizar el código.
"""

import operaciones.matematica as mat
import operaciones.geometria as geo

def main():
    """
    Función principal del programa.
    Ejecuta diferentes operaciones y muestra los resultados.
    """

    print("=== RESULTADOS DE LAS OPERACIONES MATEMÁTICAS ===")
    print("Multiplicación:", mat.multiplicacion(10, 5))
    print("División:", mat.division(10, 5))

    print("\n=== RESULTADOS DE LAS OPERACIONES GEOMÉTRICAS ===")
    print("Área rectángulo:", geo.area_rectangulo(10, 5))
    print("Perímetro rectángulo:", geo.perimetro_rectangulo(10, 5))

if __name__ == "__main__":
    main()