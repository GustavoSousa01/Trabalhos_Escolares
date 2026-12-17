estoque = {}

while True:
    print("\n1 - Adicionar Item\n2 - Visualizar Estoque\n3 - Visualizar ID\n4 - Sair")
    resp = int(input("Selecione uma opção:\n"))

    while resp < 1 or resp > 4:
        print("Resposta Inválida")
        resp = int(input("Selecione uma opção:\n"))

    match resp:
        case 1:
            idi = int(input("Selecione um ID para o item:\n"))

            while idi in estoque:
                print(f"{idi} já se encontra no estoque.")
                idi = int(input("Selecione um ID para o item:\n"))

            preco = float(input("Selecione um preço para o item:\n"))

            while preco <= 0:
                print("Preço deve ser maior que zero.")
                preco = float(input("Selecione um preço para o item:\n"))

            quant = int(input("Selecione uma quantidade para o item:\n"))

            while quant <= 0:
                print("Quantidade deve ser maior que zero.")
                quant = int(input("Selecione uma quantidade para o item:\n"))

            desc = input("Selecione uma descrição para o item:\n").strip()
            estoque[idi] = (preco, quant, desc)
            print("Item adicionado com sucesso!")

        case 2:
            if not estoque:
                print("O estoque está vazio.")
            else:
                for idi, (preco, quant, desc) in estoque.items():
                    print(f"ID: {idi} | Preço: {preco:.2f} | Quantidade: {quant} |\nDescrição: {desc}")

        case 3:
            if not estoque:
                print("O estoque está vazio.")
            else:
                idachar = int(input("Digite o ID do item que queira achar:\n"))

                if idachar not in estoque:
                    print(f"{idachar} não se encontra no estoque.")
                else:
                    preco, quant, desc = estoque[idachar]
                    print(f"ID: {idachar} | Preço: {preco:.2f} | Quantidade: {quant} |\nDescrição: {desc}")

        case 4:
            print("Saindo...")
            break