tarefas = ["estudar", "treinar"]

tarefas.append("ler")
print(tarefas)

tarefas.insert(0, "acordar")
print(tarefas)

tarefas.remove("treinar")
print(tarefas)

tarefas.sort()
print(tarefas)

print(f"Total de itens: {len(tarefas)}")
