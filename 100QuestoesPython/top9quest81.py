def nota_valida(nota):
    
    if isinstance(nota, bool) or not isinstance(nota, (int, float)):
        return False
    return 0 <= nota <= 10


def calcular_media(notas):
    
    return sum(notas) / len(notas)


def classificar_media(media):
    
    if media >= 7:
        return "aprovado"
    if media >= 4:
        return "recuperação"
    return "reprovado"


def avaliar_alunos(registros):
    
    resultados = []

    for nome, notas in registros:
        if len(notas) == 0:
            resultados.append({"nome": nome, "motivo_rejeicao": "Sem notas"})
        else:
            todas_validas = True
            for nota in notas:
                if not nota_valida(nota):
                    todas_validas = False

            if not todas_validas:
                resultados.append({"nome": nome, "motivo_rejeicao": "Nota inválida"})
            else:
                media = calcular_media(notas)
                situacao = classificar_media(media)
                resultados.append({
                    "nome": nome,
                    "media": media,
                    "situacao": situacao
                })

    return resultados


registros_alunos = []
qtd = int(input("Quantos alunos deseja cadastrar? "))

for i in range(qtd):
    nome = input(f"Nome do {i + 1}º aluno: ").strip()
    qtd_notas = int(input(f"Quantas notas deseja informar para {nome}? "))

    notas = []
    for j in range(qtd_notas):
        nota = float(input(f"Digite a {j + 1}ª nota de {nome}: "))
        notas.append(nota)

    registros_alunos.append((nome, notas))

relatorio = avaliar_alunos(registros_alunos)

print("\n--- Resultado da avaliação ---")
for res in relatorio:
    if "motivo_rejeicao" in res:
        print(f"{res['nome']}: Rejeitado ({res['motivo_rejeicao']})")
    else:
        print(f"{res['nome']}: Média {res['media']:.2f} - {res['situacao'].capitalize()}")