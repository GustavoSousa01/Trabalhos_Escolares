def registrar(item, itens=[]):
    itens.append(item)
    return itens

print(registrar("A"))
print(registrar("B"))

#Cria-se uma lista nomeada itens, ela vai existir a cada vez que se utilizar o registrar