vt = 0
itens = 0


while True:

    preco = int(input("Digite o valor do preço:\n"))

    while preco < -1:
        print("Valor Inválido")
        preco = int(input("Digite o valor do preço:\n"))

    if preco == -1:
        break

    else:
        if preco == 0:
            itens += 1
        else:
            vt += preco
            itens += 1


print(f"O valor total é de: {vt}\nA quantidade de itens é de: {itens}")


