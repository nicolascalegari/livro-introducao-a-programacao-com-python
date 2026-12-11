def faixa(inicio, fim = None, passo = 1):
    if fim is None:
        inicio, fim = 0, inicio

    atual = inicio
    while atual <= fim:
        yield atual
        atual += passo

print(list(faixa(1)))
print(list(faixa(1, 10)))
print(list(faixa(0, 10, 2)))