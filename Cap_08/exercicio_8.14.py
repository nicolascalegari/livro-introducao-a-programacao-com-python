import random
tentativa = 1

while tentativa <= 3:
    n = random.randint(1, 10)

    x = int(input("Escolha um numero entre 1 e 10: "))

    if x == n:
        print("Voce acertou!")
    else:
        print("Voce errou!")

    tentativa += 1

print("Acabaram suas tentativas!")