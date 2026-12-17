a = [1, 2]
b = a
b.append(3)
print(a)

#se b é igual a a, então a é igual a b, portanto qualquer modificação em uma das duas modificará as outras

a = [1,2]
b = a.copy()
b.append(3)

print(a, b)
