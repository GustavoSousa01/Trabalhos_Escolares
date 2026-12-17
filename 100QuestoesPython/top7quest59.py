lista = [1, 1, 1, 3, 4, 4, 2, 5]

repitidos = []
unicos = []

for i in lista:
    if i not in unicos:
        unicos.append(i)
    else:
        repitidos.append(i)

print(unicos)