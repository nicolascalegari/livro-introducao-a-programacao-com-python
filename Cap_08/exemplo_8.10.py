def faixa_int(pergunta, minimo, maximo):
    while True:

        v = int(input(pergunta))
        
        if v < minimo or v > maximo:
            print(f"Valor inválido. Digite um valor entre {minimo} e {maximo}")
        else:
            return v

faixa_int("Digite um número entre 0 e 10: ", 0, 10)