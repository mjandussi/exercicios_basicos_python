agenda = {"Ana": "9999-1111", "Bruno": "9888-2222"}

while True:
    print("\n1 - Adicionar | 2 - Buscar | 3 - Listar | 0 - Sair")
    opcao = input("Opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        agenda[nome] = telefone
        print("Contato salvo.")
    elif opcao == "2":
        nome = input("Nome: ")
        telefone = agenda.get(nome)
        if telefone:
            print(f"{nome}: {telefone}")
        else:
            print("Contato não encontrado")
    elif opcao == "3":
        for nome, telefone in agenda.items():
            print(f"{nome}: {telefone}")
    elif opcao == "0":
        print("Até logo!")
        break
    else:
        print("Opção inválida")
