"""
Exercício 07: Validação e cifra de César
Enunciado:
  a) Crie senha_forte(senha) que devolve True se a senha tiver:
     pelo menos 8 caracteres, ao menos 1 maiúscula, 1 minúscula e 1 dígito.
       senha_forte("Python123")  -> True
       senha_forte("python")     -> False
  b) Crie cifra_cesar(texto, deslocamento) que desloca cada LETRA no alfabeto
     (a-z) e mantém o resto igual. Ex.: cifra_cesar("abc xyz", 3) -> "def abc"
Dica: any(c.isupper() for c in senha); ord(letra) e chr(numero); use % 26 para dar a volta.
"""

# sua solução aqui
