nomes = ["Ana", "Bruno", "Carla"]

with open("nomes.txt", "w", encoding="utf-8") as arquivo:
    for nome in nomes:
        arquivo.write(f"{nome}\n")


with open("nomes.txt", "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print("Conteúdo gravado no arquivo:")
print(conteudo)