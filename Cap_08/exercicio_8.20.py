def gerador_fatorial(n):
    p = 1
    for v in range(1, n + 1):
        p *= v
        yield p

for n, fatorial in enumerate(gerador_fatorial(5), 1):
    print(f"{n}! = {fatorial}")