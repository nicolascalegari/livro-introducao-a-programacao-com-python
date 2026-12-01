import random

vida_jogador = 100
arvore = random.randint(1, 100)

print("Um alien esta escondido atras de uma arvore.")
print("Cada arvore foi numerada de 1 a 100")
print("Voce tem 3 tentaivas para adivinhar em que arvore")
print("o alien se esconde.")
print(arvore)

while vida_jogador > 0:
    print(f"Pontos de vida: {vida_jogador}")
    palpite = int(input("Escolha uma arvore [1-100]: "))
    if palpite == arvore:
        print("Voce acertou!")
        break
    elif palpite > arvore:
        print("Muito alto.")
    else:
        print("Muito baixo")
    dano = random.randint(5, 20)
    vida_jogador -= dano

if vida_jogador <= 0:
    print("Voce morreu!")
    print(f"O alien estava na arvore {arvore}")