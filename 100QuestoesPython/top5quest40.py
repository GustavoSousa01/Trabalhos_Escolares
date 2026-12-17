n = int(input("Digite a quantidade de temperatura:\n"))

if n <= 0:
    print("ERRO")
else:
    p = int(input("Digite a primeira temperatura:\n"))

    maior = p
    menor = p
    soma = p

    for i in range(2, n + 1):
        temp = int(input(f"Digite a {i} temperatura\n"))
        soma += temp

        if temp > maior:
            maior = temp
        elif temp < menor:
            menor = temp

media = soma / n

print("\n--- Resumo das Temperaturas ---")
print(f"Média: {media}")
print(f"Maior temperatura: {maior}")
print(f"Menor temperatura: {menor}")
        