import sys

def verifica_pagina(arquivo, linha, pagina):
    if linha == linhas:
        rodapé = f"= {nome_do_arquivo} - Página: {pagina} ="
        arquivo.write(rodapé.center(largura - 1) + "\n")
        pagina += 1
        linha = 1
    return linha, pagina


def escreve(arquivo, linha, nlinhas, pagina):
    arquivo.write(linha + "\n")
    return verifica_pagina(arquivo, nlinhas + 1, pagina)


if len(sys.argv) != 4:
    print("\nUso: exercicio_9.8.py arquivo largura linhas\n\n")
    sys.exit(1)

nome_do_arquivo = sys.argv[1]
largura = int(sys.argv[2])
linhas = int(sys.argv[3])

entrada = open(nome_do_arquivo, encoding="utf-8")
saída = open("saida_paginada.txt", "w", encoding="utf-8")

pagina = 1
linhas = 1

for linha in entrada.readlines():
    palavras = linha.rstrip().split(" ")
    linha = ""
    for p in palavras:
        p = p.strip()
        if len(linha) + len(p) + 1 > largura:
            linhas, pagina = escreve(saída, linha, linhas, pagina)
            linha = ""
        linha += p + " "
    if linha != "":
        linhas, pagina = escreve(saída, linha, linhas, pagina)

while linhas != 1:
    linhas, pagina = escreve(saída, "", linhas, pagina)

entrada.close()
saída.close()
