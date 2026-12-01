import types

def diz_o_tipo(a):
    if isinstance(a, str):
        return "String"
    elif isinstance(a, list):
        return "Lista"
    elif isinstance(a, dict):
        return "Dicionario"
    elif isinstance(a, int):
        return "Inteiro"
    elif isinstance(a, float):
        return "Decimal"
    elif isinstance(a, types.FunctionType):
        return "Funcao"
    elif isinstance(a, types.BuiltinFunctionType):
        return "Funcao interna"
    else:
        return str(type(a))

print(diz_o_tipo(10))
print(diz_o_tipo(10.5))
print(diz_o_tipo("Alo"))
print(diz_o_tipo([1, 2, 3]))
print(diz_o_tipo({"a":1,"b":50}))
print(diz_o_tipo(print))
print(diz_o_tipo(None))

