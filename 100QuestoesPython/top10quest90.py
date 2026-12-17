def _parse_inteiro_positivo(texto):
 
  limpo = texto.strip()
  if not limpo or not limpo.isdigit():
    return False, 0
  valor = int(limpo)
  if valor <= 0:
    return False, 0
  return True, valor


def _parse_preco_finito_nao_negativo(texto):
  
  limpo = texto.strip()
  if not limpo:
    return False, 0.0

  inicio = 0
  if limpo[0] in ("+", "-"):
    if len(limpo) == 1:
      return False, 0.0
    inicio = 1

  corpo = limpo[inicio:]
  if corpo.count(".") > 1:
    return False, 0.0

  sem_ponto = corpo.replace(".", "")
  if not sem_ponto or not sem_ponto.isdigit():
    return False, 0.0

  valor = float(limpo)
  inf_pos = float("inf")
  inf_neg = float("-inf")
  if valor == inf_pos or valor == inf_neg or valor != valor:
    return False, 0.0

  if valor < 0:
    return False, 0.0

  return True, valor


def _ordenar_vendas(itens):
 
  ordenada = list(itens)
  total = len(ordenada)

  for i in range(total):
    for j in range(i + 1, total):
      item_i = ordenada[i]
      item_j = ordenada[j]

      if item_j["receita"] > item_i["receita"]:
        ordenada[i], ordenada[j] = item_j, item_i
      elif item_j["receita"] == item_i["receita"] and item_j["produto"] < item_i["produto"]:
        ordenada[i], ordenada[j] = item_j, item_i

  return ordenada


def gerar_relatorio_vendas(caminho_entrada="vendas.txt", caminho_saida="relatorio_vendas.txt"):
  
  totais_por_produto = {}
  rejeicoes = []

  with open(caminho_entrada, "r", encoding="utf-8") as arquivo:
    for num_linha, linha in enumerate(arquivo, start=1):
      linha_limpa = linha.rstrip("\r\n")
      if not linha_limpa.strip():
        rejeicoes.append((num_linha, "formato inválido (linha vazia)"))
        continue

      campos = linha_limpa.split(";")
      if len(campos) != 3:
        rejeicoes.append((num_linha, "formato inválido (exige 3 campos)"))
        continue

      produto = campos[0].strip()
      if not produto:
        rejeicoes.append((num_linha, "produto vazio"))
        continue

      qtd_ok, quantidade = _parse_inteiro_positivo(campos[1])
      if not qtd_ok:
        rejeicoes.append((num_linha, "quantidade inválida (deve ser inteiro > 0)"))
        continue

      preco_ok, preco = _parse_preco_finito_nao_negativo(campos[2])
      if not preco_ok:
        rejeicoes.append((num_linha, "preço inválido (deve ser número finito >= 0)"))
        continue

      receita_item = quantidade * preco
      if produto not in totais_por_produto:
        totais_por_produto[produto] = {
            "produto": produto,
            "quantidade": 0,
            "receita": 0.0,
        }

      totais_por_produto[produto]["quantidade"] += quantidade
      totais_por_produto[produto]["receita"] += receita_item

  vendas_ordenadas = _ordenar_vendas(totais_por_produto.values())

  linhas_relatorio = ["=== RELATÓRIO DE VENDAS ==="]

  if not vendas_ordenadas:
    linhas_relatorio.append("Não há vendas válidas para gerar o resumo de produtos.")
  else:
    for item in vendas_ordenadas:
      linhas_relatorio.append(
          f"{item['produto']} | Quantidade: {item['quantidade']} | Receita: {item['receita']:.2f}"
      )

  linhas_relatorio.append("\n=== RELATÓRIO DE REJEIÇÕES ===")
  if not rejeicoes:
    linhas_relatorio.append("Nenhuma linha rejeitada.")
  else:
    for num_linha, motivo in rejeicoes:
      linhas_relatorio.append(f"Linha {num_linha}: {motivo}")

  texto_final = "\n".join(linhas_relatorio) + "\n"

  with open(caminho_saida, "w", encoding="utf-8") as saida:
    saida.write(texto_final)

  return vendas_ordenadas, rejeicoes, texto_final



arquivo_vendas = "vendas.txt"
vendas_validas, linhas_rejeitadas, relatorio = gerar_relatorio_vendas(arquivo_vendas)

print(relatorio)
if not vendas_validas:
  print(f"Aviso: nenhuma venda válida encontrada em '{arquivo_vendas}'.")