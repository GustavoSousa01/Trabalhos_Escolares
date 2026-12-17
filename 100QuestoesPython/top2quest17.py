
print("As massas digitadas devem ser em gramas")

precprod1 = float(input("Digite o preço do 1º produto:\n"))
massprod1 = int(input("Digite a massa do 1º produto:\n"))

quilprod1 = massprod1 * 0.001

lucprod1 = precprod1 * quilprod1

precpod2 = float(input("Digite o preço do 2º produto:\n"))
massprod2 = float(input("Digite a massa do 2º produto:\n"))

quilprod2 = massprod2 * 0.001

lucprod2 = precprod1 * quilprod2

if lucprod1 > lucprod2:
    print(f"O Lucro do produto 1: R${lucprod1} é maior doque o Lucro do produto 2: R${lucprod2}")
    print("Portanto o produto 1 é mais êconomico")

elif lucprod2 > lucprod1:
    print(f"O Lucro do produto 2: R${lucprod2} é maior doque o Lucro do produto 1: R${lucprod1}")
    print("Portanto o produto 2 é mais êconomico")

elif lucprod1 == lucprod2:
    print(f"Os Dois Lucros são iguais: R${lucprod1} = R${lucprod2}")