"""
Exercício 06: Conversão de temperatura
Enunciado:
  Peça uma temperatura em Celsius e mostre em Fahrenheit.
  Fórmula: F = C * 9/5 + 32
  Exemplo: 25 -> "25.0°C = 77.0°F"
Dica: converta o input para float.
"""

# sua solução aqui
conversao_celsius = input("Digite a temperatura em Celsius: ")
temperatura_celsius = float(conversao_celsius)
temperatura_fahrenheit = temperatura_celsius * 9/5 + 32
print(f'{temperatura_celsius}°C = {temperatura_fahrenheit}°F')

