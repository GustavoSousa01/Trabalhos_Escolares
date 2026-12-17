def celsius_para_fahrenheit(c):
    f = (c * 9/5) + 32
    return f


def fahrenheit_para_celsius(f):
    c = (f-32) * (5/9)
    return c


while True:
    print("1 - Celsius para Fahrenheint\n2 - Fahrenheint para Celsius\n3 - Sair")

    resp = int(input("Digite sua resposta: "))

    while resp < 1 or resp > 3:
        print("Resposta Inválida")
        resp = int(input("Digite sua resposta: "))

    match resp:
        case 1:
            c = int(input("Selecione o valor de Celsius para Transformar: "))

            print(f"{c} Graus Celsius equivalem a {celsius_para_fahrenheit(c)} Graus Fahrenheint")

        case 2:
            f = int(input("Selecione o valor de Fahrenheint para Transformar: "))

            print(f"{f} Graus Fahrenheint equivalem a {fahrenheit_para_celsius(f)} Graus Celsius")

        case 3:
            break

