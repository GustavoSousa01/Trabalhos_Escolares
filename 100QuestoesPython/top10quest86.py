def converter_nota_finita(texto_nota):
  texto = texto_nota.strip()
  if not texto:
    return False, "falha de conversão"

  inicio = 0
  if texto[0] in ("+", "-"):
    if len(texto) == 1:
      return False, "falha de conversão"
    inicio = 1

 
  corpo = texto[inicio:]
  if corpo.count(".") > 1:
    return False, "falha de conversão"

  sem_ponto = corpo.replace(".", "")
  if not sem_ponto or not sem_ponto.isdigit():
    return False, "falha de conversão"

  valor = float(texto)

  if valor == float("inf") or valor == float("-inf") or valor != valor:
    return False, "nota fora da faixa"

  if valor < 0 or valor > 10:
    return False, "nota fora da faixa"

  return True, valor


caminho_arquivo = "notas.txt"
aceitos = []
rejeicoes = []

with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
  for numero_linha, linha in enumerate(arquivo, start=1):
    linha_sem_quebra = linha.rstrip("\r\n")
    campos = linha_sem_quebra.split(";")

    if len(campos) != 2:
      rejeicoes.append((numero_linha, "formato incorreto"))
      continue

    nome = campos[0].strip()
    if not nome:
      rejeicoes.append((numero_linha, "formato incorreto"))
      continue

    valida, resultado = converter_nota_finita(campos[1])
    if not valida:
      rejeicoes.append((numero_linha, resultado))
      continue

    aceitos.append((nome, resultado))

print("Registros aceitos:")
for nome, nota in aceitos:
  print(f"  {nome}: {nota}")

print("\nRelatório de rejeições:")
if not rejeicoes:
  print("  Nenhuma linha rejeitada.")
else:
  for numero_linha, motivo in rejeicoes:
    print(f"  Linha {numero_linha}: {motivo}")