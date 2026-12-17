lado1 = int(input("Insira o 1º lado do triângulo:\n"))
lado2 = int(input("Insira o 2º lado do triângulo:\n"))
lado3 = int(input("Insira o 3º lado do triângulo:\n"))

if lado1 <= 0 or lado2 <= 0 or lado3 <= 0:
    print("Não é possível formar um Triângulo com Lados Negativos")

elif lado1 > lado2 + lado3 or lado2 > lado1 + lado3 or lado3 > lado1 + lado2:
    print("Não é possível formar um Triângulo")

elif lado1 == lado2 and lado1 == lado3:
    print("Triângulo Equilátero")

elif lado1 == lado2 or lado1 == lado3:
    print("Triângulo Isósceles")

elif lado1 != lado2 and lado1 != lado3:
    print("Triângulo Escaleno")