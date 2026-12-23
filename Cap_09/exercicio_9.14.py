import sys

if len(sys.argv) != 3:
    print("\nUso: exercicio_9.14.py entrada saida\n\n\n")
    sys.exit(1)

entrada = sys.argv[1]
saida = sys.argv[2]

arquivo = open(entrada, "r", encoding="utf-8")
arq_saida = open(saida, "w", encoding="utf-8")
branco = 0

for linha in arquivo:
    linha = linha.rstrip()
    linha = linha.replace("  ", "")
    if linha == "":
        branco += 1
    else:
        branco = 0
    if branco < 2:
        arq_saida.write(linha + "\n")

arquivo.close()
arq_saida.close()