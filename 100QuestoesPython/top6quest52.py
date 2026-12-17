
minus = 0
maius = 0
nume = 0
spaco = 0

senha = input("Crie uma senha: ")

if len(senha) < 8:
    print("senha currta demais")

else:

    for i in senha:
        if i.isupper() == True:
            maius += 1

        if i.islower() == True:
            minus += 1

        if i.isdigit() == True:
            nume += 1

        if i.isspace() == True:
            spaco += 1

    if minus > 0 and maius > 0 and nume > 0 and spaco == 0:
        print("Senha válida")
    else:
        print("senha Inválid")


        
    