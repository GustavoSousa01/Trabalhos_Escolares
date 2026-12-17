import random

numeros = []

for i in range(1, 11):
    numeros.append(random.randrange(1, 11))

dic = {}

for i in numeros:
    if i in dic:
        dic[i] += 1
    else:
        dic[i] = 1

print(dic)