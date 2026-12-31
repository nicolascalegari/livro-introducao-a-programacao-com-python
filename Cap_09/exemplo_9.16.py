import json
from pathlib import Path
with Path("lista.json").open(encoding="utf-8") as arquivo:
    turma = json.load(arquivo)
for aluno in turma:
    print("Nome:", aluno["nome"])
    print("Notas:", aluno["notas"])
    print("Media:", sum(aluno["notas"]) / len(aluno["notas"]))
    print()