
ent = int(input("Digite a altura da imagem:\n"))

while ent < 1 or ent > 20:
    print("Entrada Inválida")
    ent = int(input("Digite a altura da imagem:\n"))
    
print("-------------------------------")

s = ""

for i in range(1, ent + 1):
    s += str(i)
    print(s)
    
    
    
    