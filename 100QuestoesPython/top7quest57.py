nt1 = 5
nt2 = 3.5
nt3 = 10
nt4 = 8.6
nt5 = 7

notas = []

notas.append(nt1)
notas.append(nt2)
notas.append(nt3)
notas.append(nt4)
notas.append(nt5)

soma = 0

for i in notas:
    soma += i

media = soma / len(notas)

maiores = []
menores = []

for i in notas:
    if i > media:
        maiores.append(i)
    elif i < media:
        menores.append(i)

print(media, maiores, menores)