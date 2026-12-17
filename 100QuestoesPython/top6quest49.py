a = 0
e = 0
i = 0
o = 0
u = 0

txt = str(input("Digite seu texto: ")).lower()

for j in txt:
    if j == "a":
        a+= 1
    elif j == "e":
        e+= 1
    elif j == "i":
        i+= 1
    elif j == "o":
        o+= 1
    elif j == "u":
        u+= 1

print(f"A: {a}\nE: {e}\nI: {i}\nO: {o}\nU: {u}\nSoma: {a+e+i+o+u}")