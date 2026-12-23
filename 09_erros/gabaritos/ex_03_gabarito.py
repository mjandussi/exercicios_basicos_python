def ler_item(lista, posicao_texto):
    try:
        posicao = int(posicao_texto)
        item = lista[posicao]
    except ValueError:
        print("Posição inválida")
    except IndexError:
        print("Posição fora da lista")
    else:
        print("Leitura ok")
        return item
    finally:
        print("Fim da leitura")


itens = ["a", "b", "c", "d", "e"]
for pos in ("3", "abc", "10"):
    print(ler_item(itens, pos))
    print("---")
