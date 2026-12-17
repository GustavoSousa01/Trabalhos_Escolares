
aluno  = {
    "Nome": "Gustavo Nogueira de Sousa",
    "Idade": 16,
    "Curso": "Desenvolvimento de Sistema"
    }

#aluno["email"] não existe no dicionario aluno

print(aluno.get("email", "Não Informado"))

