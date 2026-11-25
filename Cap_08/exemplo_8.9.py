v = int(input("Digite um valor entre 0 e 5: "))

while True:
    if v < 0 or v > 5:
        print("Valor inválido.")
    else:
        break