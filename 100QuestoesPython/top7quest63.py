lugares = [["L" for j in range(5)] for i in range(6)]

while True:
    print("1 - Mostrar Sala\n2 - Reservar\n3 - Cancelar Reserva\n4 - Sair")

    resp = int(input("Digite sua resposta: "))

    while resp < 1 or resp > 4:
        print("resposta Inválida")
        resp = int(input("Digite sua resposta: "))

    match resp:
        case 1:
            for i in range(len(lugares)):
                print(f"Coluna {i + 1}: {lugares[i]}")

        case 2:
            col = int(input("Selecione uma coluna para reservar seu lugar: "))

            while col < 1 or col > len(lugares):
                print("Coluna Inválida ou Inexistente")
                col = int(input("Selecione uma coluna para reservar seu lugar: "))

            print(lugares[col - 1])

            lug = int(input("Selecione um local para reservar: "))

            while lug < 1 or lug > len(lugares[col - 1]):
                print("Lugar Inválido ou Inexistente")
                lug = int(input("Selecione um local para reservar: "))

            lugares[col - 1][lug - 1] = "O"

            print("Reserva Adicionada")

        case 3:
            colr = int(input("Selecione uma coluna para cancelar a reserva: "))

            while colr < 1 or colr > len(lugares):
                print("Coluna Inválida ou Inexistente")
                colr = int(input("Selecione uma coluna para cancelar a reserva: "))

            print(lugares[colr - 1])

            lugr = int(input("Selecione um local para cancelar a reserva: "))

            while lugr < 1 or lugr > len(lugares[col - 1]):
                print("Lugar Inválido ou Inexistente")
                lugr = int(input("Selecione um local para cancelar a reserva: "))

            lugares[colr - 1][lugr - 1] = "L"

            print("Reserva Cancelada")

        case 4:
            print("Saindo.....")
            break
            




                        

                        