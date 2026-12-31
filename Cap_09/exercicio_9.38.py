import json
import os

def ler_notas():
    notas = []
    for i in range(4):
        nota = float(input(f"Digite a {i+1}ª nota: "))
        notas.append(nota)
    return notas

def carregar_dados():
    # Se o arquivo não existir, retorna uma lista vazia
    if not os.path.exists("aluno_notas.json"):
        return []

    try:
        with open("aluno_notas.json", "r") as arquivo:
            return json.load(arquivo)
    except json.JSONDecodeError:
        return []

# Leitura dos dados existentes
alunos = carregar_dados()

# Leitura dos novos dados
nome = input("Digite o nome do aluno: ")
notas = ler_notas()

# Criação do dicionário com os novos dados
novo_aluno = {"nome": nome, "notas": notas}

# Verifica se o aluno já existe e atualiza, ou adiciona novo aluno
aluno_existente = False
for i, aluno in enumerate(alunos):
    if aluno["nome"] == nome:
        alunos[i] = novo_aluno
        aluno_existente = True
        break

if not aluno_existente:
    alunos.append(novo_aluno)

# Salvando todos os dados no arquivo JSON
with open("aluno_notas.json", "w") as arquivo:
    json.dump(alunos, arquivo, indent=4)

print("Dados do aluno salvos com sucesso no arquivo 'aluno_notas.json'.")