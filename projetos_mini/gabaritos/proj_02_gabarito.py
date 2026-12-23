PALAVRA = "python"
MAX_ERROS = 6

tentativas = set()
erros = 0


def mostrar_palavra():
    return " ".join(l if l in tentativas else "_" for l in PALAVRA)


while True:
    print(f"\n{mostrar_palavra()}   (erros: {erros}/{MAX_ERROS})")

    if all(l in tentativas for l in PALAVRA):
        print("Você ganhou!")
        break
    if erros >= MAX_ERROS:
        print("Você perdeu!")
        break

    letra = input("Letra: ").strip().lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Digite uma única letra")
        continue
    if letra in tentativas:
        print("Você já tentou essa letra")
        continue

    tentativas.add(letra)
    if letra not in PALAVRA:
        erros += 1
        print("Não tem essa letra")

print(f"A palavra era: {PALAVRA}")
