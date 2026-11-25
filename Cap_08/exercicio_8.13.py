def valida_entrada(mensagem, opcoes_validas):
    opcoes = opcoes_validas.lower()
    while True:
        escolha = input(mensagem)
        if escolha.lower() in opcoes:
            break
        print("Erro: opção inválida. Redigite.\n")
    return escolha

print(valida_entrada("Escolha uma opção:", "abcde"))