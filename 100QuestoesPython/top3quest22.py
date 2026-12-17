
n1 = int(input("Digite sua parcial: "))
n2 = int(input("Digite sua bimestral: "))

if n1 < 0 or n1 > 10 or n2 < 0 or n2 > 10:
    print("Nota Inválida")
else:
    md = (n1 + n2)/2

    if md >= 7:
        print("Aprovado")
    elif 4 <= md <= 7:
        print("Recuperação")
    else:
        print("Reprovado")

