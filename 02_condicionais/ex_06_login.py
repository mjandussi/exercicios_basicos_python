"""
Exercício 06: Comparação de strings
Enunciado:
  Defina usuario_correto = "admin" e senha_correta = "1234".
  Peça usuário e senha. Se ambos baterem, mostre "Acesso liberado";
  senão, mostre "Usuário ou senha incorretos".
Dica: == compara valores; 'and' exige que as duas condições sejam verdadeiras.
"""

usuario_correto = "admin"
senha_correta = "1234"

# sua solução aqui
input_usuario = input("Digite o usuário: ")
input_senha = input("Digite a senha: ")
if input_usuario == usuario_correto and input_senha == senha_correta:
    print("Acesso liberado")
else:
    print("Usuário ou senha incorretos")
