quant = int(input("Selecione a quantidade de participantes: "))

participantes = {}

while len(participantes) < quant:
    idi = input("Digite o ID para o Participante: ")

    while idi in participantes:
        print("ID já existente")
        idi = input("Digite o ID para o Participante: ")

    nome = str(input("Digite o Nome para o Participante: "))

    pont = int(input("Digite a Pontuação para o Participante: "))

    while pont <= 0:
        print("Pontuação Negativa não aceita")
        pont = int(input("Digite a Pontuação para o Participante: "))

    participantes[idi] = nome, pont

maior_pontuacao = max(dados[1] for dados in participantes.values())

print(f"\nMaior pontuação: {maior_pontuacao}")
for idi, (nome, pont) in participantes.items():
    if pont == maior_pontuacao:
        print(f"ID: {idi} | Nome: {nome} | Pontos: {pont}")