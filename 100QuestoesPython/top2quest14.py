pc = int(input("Digite a quantidade de peças: "))
cap = int(input("Digite a capacidade por caixa: "))

quantcp = pc // cap
quantres = pc % cap

print(f"{quantcp} Caixas Completas\n{quantres} Peças Restantes e Necessárias")