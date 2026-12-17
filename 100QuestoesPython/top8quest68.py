contatos = {}

while True:
    print("1 - Cadastrar\n2 - Consultar\n3 - Excluir\n4 - Sair")

    resp = int(input("Digite sua resposta:\n"))

    while resp < 1 or resp > 4:
        print("resposta Inválida")
        resp = int(input("Digite sua resposta:\n"))

    match resp:
        case 1:
            ident = input("Digite seu Identificador Único:\n").strip()

            while len(ident) >= 7 :
                print("ID muito extenso")
                ident = input("Digite seu Identificador Único:\n").strip()

            nome = str(input("Digite seu Nome:\n"))

            tele = str(input("Digite seu Telefone:\n"))

            while tele[2] != "-":
                print("Telefone Inválido")
                tele = str(input("Digite seu Telefone:\n"))

            contatos[ident] = (nome, tele)

        case 2:
            if not contatos:
                print("Sem contatos")
            else:
                for ident, (nome, tele) in contatos.items():
                    print(f"ID: {ident}\nNome: {nome}\nTelefone: {tele}")

        case 3:
            tentaident = input("Digite o Identificador Único que deseja retirar:\n").strip()

            while len(ident) >= 7 :
                print("ID muito extenso")
                tentaident = input("Digite o Identificador Único que deseja retirar:\n").strip()

            if tentaident in contatos:
                contatos.pop(tentaident)
                print("Contato Apagado")
            else:
                print("Contato Inexistente")

        case 4:
            break

