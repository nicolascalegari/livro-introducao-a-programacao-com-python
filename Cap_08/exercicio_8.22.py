import math
import operator
from functools import partial

def executa_unario(operacao, simbolo, operando1):
    resultado = operacao(float(operando1))
    print(f"{simbolo} {operando1} = {resultado}")

def executa(operacao, simbolo, operando1, operando2):
    resultado = operacao(float(operando1, float(operando2)))
    print(f"{operando1} {simbolo} = {operando2} = {resultado}")

operacoes = {
    "+": partial(executa, operator.add, "+"),
    "-": partial(executa, operator.sub, "-"),
    "*": partial(executa, operator.mul, "×"),
    "/": partial(executa, operator.truediv, "÷"),
    "raiz": partial(executa_unario, math.sqrt, "raiz quadrada de "),
    "potência": partial(executa, operator.pow, "potência"),
}

operando1 = input("Operador 1: ")
operacao = input("Operação: ").strip().lower()

if operacao in operacoes:
    if operacao == "raiz":  # Raiz tem apenas um operador
        operacoes[operacao](operando1)
    else:
        operando2 = input("Operador 2: ")
        operacoes[operacao](operando1, operando2)
else:
    print("Operação inválida!")