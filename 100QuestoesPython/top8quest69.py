alunos_errado = {}

alunos_errado["Maria"] = {"turma": "1A", "telefone": "(85) 99999-1111"}
alunos_errado["Maria"] = {"turma": "2B", "telefone": "(85) 98888-2222"}

print("Com colisão de chaves:", alunos_errado)

"""
Na primeira linha, "Maria" recebe os dados da primeira aluna. Na segunda linha, "Maria" aponta para um novo dicionário, mudando o valor anterior porque dicionários não permitem chaves duplicadas
"""

alunos = {}

alunos["2026001"] = {"nome": "Maria", "telefone": "(85) 99999-1111"}
alunos["2026002"] = {"nome": "Maria", "telefone": "(85) 98888-2222"}

for matricula, dados in alunos.items():
    print(f"Matrícula: {matricula} | Nome: {dados['nome']} | Telefone: {dados['telefone']}")

