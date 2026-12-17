'''
Caso 1: Nota >= 7 é aprovado
Caso 2: Nota >= 4 é recuperação
Caso 3: Nota < 4 é reprovado

Seguindo essa lógica, se a nota for 8, como ela é maior doque 7 e não é igual a 7, significa que sera aprovado por meio da filtração que a estrutura IF realizará, não é uma classificação unica pois engloba todos os números maiores doque 7, por mais que tenha o igual a 7, '''

nota = int(input("Digite sua nota:\n"))

if nota > 10 or nota < 0:
    print("Nota Inválida")
else:
    if nota >= 7:
        print("Aprovado")
    elif nota >= 4 and nota < 7:
        print("Recuperação")
    elif nota < 4:
        print("Reprovado")
