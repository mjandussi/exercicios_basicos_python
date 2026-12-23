"""
Exemplo 01 (parte 2 de 2): ARQUIVO DE USO
Importa as funções do módulo exemplo_01_funcoes.py e as utiliza.
Rode este arquivo: python exemplo_01_uso.py
Repare que ele NÃO imprime os testes do módulo, graças ao
if __name__ == "__main__": que está no exemplo_01_funcoes.py.
"""
from exemplo_01_funcoes import calcular_soma, calcular_media, verificar_par_ou_impar

# Exemplo de uso das funções importadas, com um exemplo com todas as funções.
# Vamos calcular a soma de dois números, a média de uma lista e verificar se um número é par ou ímpar.
# Calculando a soma de dois números

num1 = 15
num2 = 20 
num3 = 30
# como fazer a lista inteligente com estes numeros de cima?

lista_numeros = [num1, num2, num3, 40, 50] 

soma = calcular_soma(num1, num2)
media = calcular_media(lista_numeros)   
par_ou_impar = verificar_par_ou_impar(num1)

print(f'A soma de {num1} e {num2} é: {soma}')   
print(f'A média dos números {lista_numeros} é: {media}')    
print(f'O número {num1} é: {par_ou_impar}')