def imprime_listas(lista, nivel=0, caractere="", incremento=2):
    for x in lista:
        if isinstance(x, int):
            print(f"{caractere * (nivel * incremento)}{x}")
        else:
            imprime_listas(x, nivel + 1, caractere, incremento)

print(imprime_listas([1, 2, 3, [4, 5, 6, [7, 8, 9]], 10], caractere="*", incremento=4))