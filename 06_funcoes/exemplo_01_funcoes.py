"""
Exemplo 01 (parte 1 de 2): MÓDULO DE FUNÇÕES
Só define funções (calcular_soma, calcular_media, verificar_par_ou_impar).
Os testes ficam no fim, dentro de if __name__ == "__main__":
e o uso das funções está em exemplo_01_uso.py.
"""


# Exemplo de uma simples função em Python que calcula a soma de dois números.
def calcular_soma(a, b):
    """
    Função que calcula a soma de dois números.

    Parâmetros:
    a (int ou float): O primeiro número.
    b (int ou float): O segundo número.

    Retorna:
    int ou float: A soma de a e b.
    """
    return a + b

##############################################################################################

# Agora uma função mais complexa que calcula a média de uma lista de números.
def calcular_media(lista):
    """
    Função que calcula a média de uma lista de números.

    Parâmetros:
    lista (list): Uma lista de números (int ou float).

    Retorna:
    float: A média dos números na lista.
    """
    if not lista:
        return 0  # Retorna 0 se a lista estiver vazia
    return sum(lista) / len(lista)

##############################################################################################

# Agora quero fazer um programa que leia um número inteiro e diga se ele é par ou ímpar.
def verificar_par_ou_impar(numero):
    """
    Função que verifica se um número é par ou ímpar.

    Parâmetros:
    numero (int): O número a ser verificado.

    Retorna:
    str: "Par" se o número for par, "Ímpar" se for ímpar.
    """
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"


# Os exemplos abaixo só rodam quando este arquivo é executado diretamente,
# e não quando ele é importado por outro arquivo.
if __name__ == "__main__":
    print(f'A soma dos números é: {calcular_soma(3, 5)}')

    numeros = [1, 2, 3, 4, 5]
    print(f'A média dos números é: {calcular_media(numeros)}')

    print(f'O número 7 é: {verificar_par_ou_impar(7)}')


    