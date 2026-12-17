import random

lista = []

while len(lista) < 12:
    v = int(input("Digite um valor para por na lista: "))
    lista.append(v)

print("Tamanho máximo atingido")

matriz = []

mt1 = []
mt2 = []
mt3 = []

for i in range(4):
    v = random.choice(lista)
    mt1.append(v)
    lista.remove(v)

for i in range(4):
    v = random.choice(lista)
    mt2.append(v)
    lista.remove(v)

for i in range(4):
    v = random.choice(lista)
    mt3.append(v)
    lista.remove(v)

matriz.append(mt1)
matriz.append(mt2)
matriz.append(mt3)

ts1 = 0
ts2 = 0
ts3 = 0
ts4 = 0
tv1 = 0
tv2 = 0
tv3 = 0
total = 0

print(matriz)

for cada in matriz:
    ts1 += cada[0]
    ts2 += cada[1]
    ts3 += cada[2]
    ts4 += cada[3]

for i in matriz[0]:
    tv1 += i

for i in matriz[1]:
    tv2 += i

for i in matriz[2]:
    tv3 += i

total = tv1 + tv2 + tv3

print(f"------- Relátorio de Vendas --------\nTotal Semana 1: {ts1}\nTotal Semana 2: {ts2}\nTotal Semana 3: {ts3}\nTotal Semana 4: {ts4}\nTotal Vendedor 1: {tv1}\nTotal Vendedor 2: {tv2}\nTotal Vendedor 3: {tv3}\nTotal: {total}")

