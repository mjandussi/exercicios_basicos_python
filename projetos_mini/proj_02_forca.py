"""
Projeto 02: Jogo da forca
Usa: strings, listas, sets, laço, condicionais.
Enunciado:
  A palavra secreta é "python" (depois você pode sortear de uma lista).
  - Mostre a palavra com "_" nas letras não descobertas: "_ y _ _ _ n"
  - O jogador tem 6 erros permitidos e digita uma letra por vez
  - Ignore maiúsculas; avise se a letra já foi tentada (sem punir)
  - Rejeite entradas que não sejam uma única letra
  - Ganha ao descobrir todas as letras; perde ao esgotar os erros
  - Ao final, revele a palavra
Dica: guarde as tentativas em um set; "ganhou" = todas as letras da palavra estão no set.
"""

PALAVRA = "python"

# sua solução aqui
