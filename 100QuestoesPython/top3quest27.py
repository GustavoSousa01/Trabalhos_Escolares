preco = 0

vf = 0

ci = int(input("Digite o valor do Consumo Inteiro em m³:\n"))

if ci <= 0:
    print("Valor Inválido")

else:
    if ci > 0:
        if ci >= 10:
            vf += 10 * 2
            ci -= 10
        else:
            vf += ci * 2
            ci = 0
            
    if ci > 0:
        if ci >= 10:
            vf += 10 * 3
            ci -= 10
        else:
            vf += ci * 3
            ci = 0

    if ci > 0:
        vf += ci * 5


print("R$",vf)


