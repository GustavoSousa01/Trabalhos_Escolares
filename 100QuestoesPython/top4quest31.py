v = 0
n = 0

num = int(input("Digite um Número:\n"))

while num == 0:
    print("Número não aceito")

while num > 0:
    v += num
    num -= 1
    n += 1

while num < 0:
    v += num
    num += 1
    n += 1

print(f"A soma dos números anteriores é: {v}\nA quantidade de números anteriores é: {n}")

