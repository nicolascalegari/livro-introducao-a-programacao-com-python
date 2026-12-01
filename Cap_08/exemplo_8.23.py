import random

max_tentativas = 3
arvore = random.randint(1, 100)

print("Um alien esta escondido atras de uma arvore.")
print("Cada arvore foi numerada de 1 a 100")
print("Voce tem 3 tentaivas para adivinhar em que arvore")
print("o alien se esconde.")
print(arvore)

for tentativa in range(1, max_tentativas + 1):
    palpite = int(input(f"Arvore {tentativa}/{max_tentativas}: "))
    if palpite == arvore:
        print(f"Voce acertou na {tentativa}\u00AA tentativa")
        break
    elif palpite > arvore:
        print("Muito alto")
    else:
        print("Muito baixo")
else:
    print("Voce nao conseguiu acetar.")
    print(f"O alien estava na arvore {arvore}")