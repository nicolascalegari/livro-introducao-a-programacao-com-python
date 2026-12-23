def le_numero(arquivo):
    while True:
        numero = arquivo.readline()
        if numero == "":
            return None
        if numero.strip() != "":
            return int(numero)

def escreve_numero(arquivo, n):
    arquivo.write(f"{n}\n")

pares = open("pares.txt", "r")
impares = open("impares.txt", "r")
pares_impares = open("paresimpares.txt", "w")
npar = le_numero(pares)
nimpar = le_numero(impares)

while True:
    if npar is None and nimpar is None:
        break

    if npar is not None and (nimpar is None or npar <= nimpar):
        escreve_numero(pares_impares, npar)
        npar = le_numero(pares)
    if nimpar is not None and (npar is None or nimpar <= npar):
        escreve_numero(pares_impares, nimpar)
        nimpar = le_numero(impares)

pares_impares.close()
pares.close()
impares.close()