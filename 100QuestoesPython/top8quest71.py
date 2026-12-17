nomes = ["Gustavo", "Joao", "Samuel", "Romário", "Ppppp"]
matriculas = [1, 3, 4, 5, 6]
matriculados = {}

for i in range(len(nomes)):
    matriculados[nomes[i]] = matriculas[i]

print(matriculados)