lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

ordenado = []

for i in range(len(lista)):
    ordenado.append(max(lista))
    lista.remove(max(lista))

print(ordenado[1])
