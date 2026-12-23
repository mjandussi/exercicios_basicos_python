import math
import random
from datetime import date

# a) math
print(math.sqrt(144))              # 12.0
print(f"{math.pi:.4f}")            # 3.1416
print(math.ceil(7.2))              # 8

# b) random (seed fixa para repetir o resultado)
random.seed(42)
print(random.randint(1, 100))
print(random.choice(["Ana", "Bruno", "Carla"]))
numeros = [1, 2, 3, 4, 5]
random.shuffle(numeros)
print(numeros)

# c) datetime
hoje = date.today()
print(hoje.strftime("%d/%m/%Y"))
fim_do_ano = date(hoje.year, 12, 31)
print(f"Faltam {(fim_do_ano - hoje).days} dias para 31/12")
