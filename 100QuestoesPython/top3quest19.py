'''
If é se, se uma condição for verdadeira ou falsa
elif é outra condição aplicada acima do if, se outra condição for verdadeira ou falsa
else é o se não, todas as ocasioes diferentes do if e do elif se ele existir
'''

num = int(input("Digite um número"))

if num > 0:
    print("O número é positivo")
elif num < 0:
    print("O número é negativo")
else:
    print("O número é zero")