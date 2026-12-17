romarioalvesdesousa = True
saldo = 0

while romarioalvesdesousa:
    print("1 - Depositar\n2 - Sacar\n3 - Consultar Saldo\n0 - Sair")
    
    resp = int(input("Selecione sua resposta:\n"))
    
    match resp:
        case 0:
            break
        case 1:
            valor = float(input("Adicione um valor para depositar ao saldo:\n"))
            if valor < 0:
                print("Valor negativo")
            else:
                saldo += valor
        case 2:
            valor = float(input("Adicione um valor para sacar do saldo:\n"))
            if valor > saldo:
                print("Saldo Insuficiente")
            elif valor < 0:
                print("Valor negativo")
            else:
                saldo -= valor
        case 3:
            print(saldo)
            
        case _:
            print("Seleção Inválida")
    