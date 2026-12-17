
#Codigo não Corrigido

cep = float(input("Digite seu CEP:\n"))
qalun = float(input("Digite a quantidade de alunos:\n"))
precprod = float(input("Digite o preço de um produto:\nR$"))
resp = float(input("Digite sua resposta:\n"))

'''
O tipo adequado ao cep é str ou apenas input, pois ele mistura números e um sinal
de negativo para a separação, portanto deve ser lido como string ja que se fosse
int o programa interpretaria como uma subtração ou daria erro

O tipo adequado ao qalun é int, ja que nao existe a possibilidade de um aluno ser
meio, portanto a quantidade de alunos deve ser unica e inteira, um aluno é um e 
não pode ser um e meio, seguindo assim aos demais números

O tipo adequado ao precprod é float, pois é um número decimal, um valor que termina
com duas casas decimais ",00" e possui um valor de saldo

O tipo adequado a resp é str, pois é uma string, uma resposta, que tem valor de texto
portanto não pode ser número, nem número com texto, apenas sim/não
'''

#Codigo Corrigido

cep = input("Digite seu CEP:\n") #ou str(input("Digite seu CEP:\n"))
qalun = int(input("Digite a quantidade de alunos:\n"))
precprod = float(input("Digite o preço de um produto:\nR$"))
resp = str(input("Digite sua resposta:\n"))
