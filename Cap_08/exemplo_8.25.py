L = ["a",["b","c","d"],"e"]

for x in L:
    if isinstance(x, str):
        print(x)
    else:
        print("Lista:", end="")

        for z in x:
            print(f" {z}", end="")
        print()