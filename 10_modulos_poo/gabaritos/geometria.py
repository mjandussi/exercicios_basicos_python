import math


def area_retangulo(b, h):
    return b * h


def area_circulo(r):
    return math.pi * r ** 2


def perimetro_quadrado(lado):
    return 4 * lado


if __name__ == "__main__":
    # só roda quando este arquivo é executado diretamente
    print("Testes de geometria.py")
    print(area_retangulo(4, 5))
    print(round(area_circulo(3), 2))
    print(perimetro_quadrado(6))
