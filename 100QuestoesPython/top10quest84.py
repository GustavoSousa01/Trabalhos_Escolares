caminho_arquivo = "nomes.txt"
nomes_aceitos = []

try:
    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            nome = linha.strip()
            if nome:
                nomes_aceitos.append(nome)

except FileNotFoundError:
    print(f"Não foi possível encontrar o arquivo '{caminho_arquivo}'. Verifique se ele existe e tente novamente.")
    
else:
    print("Nomes aceitos:")
    for nome in nomes_aceitos:
        print(f"- {nome}")
    print(f"\nTotal de nomes exibidos: {len(nomes_aceitos)}")