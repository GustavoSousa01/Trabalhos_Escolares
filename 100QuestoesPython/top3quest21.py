v1 = int(input("Digite um valor: "))
v2 = int(input("Digite outro valor: "))

if v1 > v2:
    print(f"{v1} > {v2}")
elif v2 > v1:
    print(f"{v2} > {v1}")
else:
    print(f"{v2} = {v1}")