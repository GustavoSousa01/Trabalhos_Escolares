#Codigo não Corrigido

idade = input("idade: ")

print(idade + 1)

'''
O programa falha pois a variavel idade não é especificada como valor inteiro ou flutuante, portanto não há como somar um texto a um valor, ja que o input lê todos os dados como string(texto)
'''

#Codigo Corrigido

idade = int(input("idade: "))

print(idade + 1)

"""
Caso o usuario digitar dezoito após a correçãao, não será possivel ler um texto como valor de númeral, já se fosse antes da correção daria no mesmo erro, pois o valor dezoito é 18, e não dezoito
"""