s = 0
q = 0

while True:
    nota = int(input("Digite sua nota:\n"))

    while nota > 10 or nota < -1:
        print("Nota inválida")
        nota = int(input("Digite sua nota:\n"))

    if nota == -1:
        md = s/q
        print(md)
        break

    else:
        s += nota
        q += 1


"""
A verificação if nota == 1 deve acontecer antes da soma de nota a s porque se s for -1, o valor seria adicionado antes de checar sua função
"""