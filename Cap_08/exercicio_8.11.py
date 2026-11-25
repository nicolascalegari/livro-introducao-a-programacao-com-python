def valida_string(s, min, max):
    tamanho = len(s)
    return min <= tamanho <= max

print(valida_string("", 1, 5))
print(valida_string("abc", 2, 5))
print(valida_string("abcdefg", 3, 5))
print(valida_string("abcdefg", 1, 10))
print(valida_string("nicolas", 1, 5))