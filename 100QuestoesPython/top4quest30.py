nota = int(input("Digite sua Nota:\n"))

while nota <= 0 or nota > 10:
    print("Nota Inválida")
    nota = int(input("Digite sua Nota:\n"))