import json
from pathlib import Path

ARQUIVO = Path(__file__).parent / "tarefas.json"


def carregar():
    if ARQUIVO.exists():
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def salvar(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=2, ensure_ascii=False)


def listar(tarefas):
    if not tarefas:
        print("Nenhuma tarefa")
    for i, t in enumerate(tarefas, start=1):
        marca = "x" if t["feita"] else " "
        print(f"{i}. [{marca}] {t['titulo']}")


def ler_indice(tarefas):
    """Pede o número da tarefa e devolve o índice da lista, ou None se for inválido."""
    try:
        numero = int(input("Número da tarefa: "))
    except ValueError:
        print("Digite apenas números")
        return None
    if not 1 <= numero <= len(tarefas):
        print("Tarefa inexistente")
        return None
    return numero - 1


tarefas = carregar()

while True:
    print("\n1 - Adicionar | 2 - Listar | 3 - Concluir | 4 - Remover | 0 - Sair")
    opcao = input("Opção: ").strip()

    if opcao == "1":
        titulo = input("Título: ").strip()
        if titulo:
            tarefas.append({"titulo": titulo, "feita": False})
            salvar(tarefas)
    elif opcao == "2":
        listar(tarefas)
    elif opcao == "3":
        i = ler_indice(tarefas)
        if i is not None:
            tarefas[i]["feita"] = True
            salvar(tarefas)
    elif opcao == "4":
        i = ler_indice(tarefas)
        if i is not None:
            removida = tarefas.pop(i)
            salvar(tarefas)
            print(f"Removida: {removida['titulo']}")
    elif opcao == "0":
        break
    else:
        print("Opção inválida")
