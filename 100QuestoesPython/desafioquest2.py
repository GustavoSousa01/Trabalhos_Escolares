from datetime import date


def _eh_inteiro_nao_negativo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor >= 0


def _eh_inteiro_positivo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor > 0


def _dias_no_mes(ano, mes):
  if mes in (1, 3, 5, 7, 8, 10, 12):
    return 31
  if mes in (4, 6, 9, 11):
    return 30
  if mes == 2:
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
    return 29 if bissexto else 28
  return 0


def parse_data_iso(texto_data):
  if not isinstance(texto_data, str):
    return None

  partes = texto_data.split("-")
  if len(partes) != 3:
    return None

  ano_str, mes_str, dia_str = partes
  if (
      len(ano_str) != 4
      or len(mes_str) != 2
      or len(dia_str) != 2
      or not ano_str.isdigit()
      or not mes_str.isdigit()
      or not dia_str.isdigit()
  ):
    return None

  ano = int(ano_str)
  mes = int(mes_str)
  dia = int(dia_str)

  if ano < 1 or mes < 1 or mes > 12:
    return None

  max_dia = _dias_no_mes(ano, mes)
  if dia < 1 or dia > max_dia:
    return None

  return date(ano, mes, dia)


def _ordenar_lotes(lotes):
  ordenada = list(lotes)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      a = ordenada[i]
      b = ordenada[j]
      if b["data_validade"] < a["data_validade"] or (
          b["data_validade"] == a["data_validade"] and b["lote"] < a["lote"]
      ):
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def processar_vendas(lotes_entrada, pedidos, data_referencia_str):
  data_ref = parse_data_iso(data_referencia_str)
  if data_ref is None:
    return None

  lotes = []
  codigos_lote = set()
  for item in lotes_entrada:
    if not isinstance(item, dict):
      continue
    lote_id = item.get("lote", "")
    produto = item.get("produto", "")
    validade_str = item.get("validade", "")
    saldo = item.get("saldo", -1)
    dt_val = parse_data_iso(validade_str)

    if (
        not isinstance(lote_id, str)
        or not lote_id.strip()
        or lote_id in codigos_lote
        or not isinstance(produto, str)
        or not produto.strip()
        or dt_val is None
        or not _eh_inteiro_nao_negativo(saldo)
    ):
      continue

    codigos_lote.add(lote_id)
    lotes.append({
        "lote": lote_id,
        "produto": produto,
        "validade": validade_str,
        "data_validade": dt_val,
        "saldo": saldo,
    })

  lotes_vencidos = [
      lote for lote in _ordenar_lotes(lotes) if lote["data_validade"] < data_ref
  ]
  retiradas_por_lote = {}
  pedidos_recusados = []

  for indice, pedido in enumerate(pedidos, start=1):
    if not isinstance(pedido, dict):
      pedidos_recusados.append((indice, "Pedido malformado"))
      continue

    produto = pedido.get("produto", "")
    quantidade = pedido.get("quantidade", 0)

    if not isinstance(produto, str) or not produto.strip():
      pedidos_recusados.append((indice, "Produto inválido"))
      continue

    if not _eh_inteiro_positivo(quantidade):
      pedidos_recusados.append((indice, "Quantidade inválida"))
      continue

    candidatos = _ordenar_lotes([
        lote
        for lote in lotes
        if lote["produto"] == produto
        and lote["data_validade"] >= data_ref
        and lote["saldo"] > 0
    ])

    if not candidatos:
      pedidos_recusados.append((
          indice,
          f"Produto '{produto}' inexistente ou sem lotes válidos disponíveis",
      ))
      continue

    disponivel_total = sum(lote["saldo"] for lote in candidatos)
    if disponivel_total < quantidade:
      pedidos_recusados.append((
          indice,
          f"Saldo insuficiente para '{produto}' (solicitado: {quantidade}, disponível: {disponivel_total})",
      ))
      continue

    restante = quantidade
    for lote in candidatos:
      if restante == 0:
        break
      retirar = lote["saldo"] if lote["saldo"] < restante else restante
      lote["saldo"] -= retirar
      restante -= retirar
      cod_lote = lote["lote"]
      retiradas_por_lote[cod_lote] = retiradas_por_lote.get(cod_lote, 0) + retirar

  return {
      "data_referencia": data_ref,
      "retiradas": retiradas_por_lote,
      "saldos_finais": _ordenar_lotes(lotes),
      "lotes_vencidos": lotes_vencidos,
      "recusados": pedidos_recusados,
  }


lotes_iniciais = [
    {"lote": "L-VENC", "produto": "CAFE", "validade": "2026-12-01", "saldo": 20},
    {"lote": "L-02", "produto": "CAFE", "validade": "2026-12-25", "saldo": 6},
    {"lote": "L-01", "produto": "CAFE", "validade": "2026-12-25", "saldo": 5},
    {"lote": "L-03", "produto": "CAFE", "validade": "2027-01-10", "saldo": 10},
    {"lote": "L-CH-1", "produto": "CHA", "validade": "2027-02-01", "saldo": 4},
]

pedidos_teste = [
    {"produto": "CAFE", "quantidade": 14},
    {"produto": "SUCO", "quantidade": 2},
    {"produto": "CAFE", "quantidade": 8},
]

resultado = processar_vendas(lotes_iniciais, pedidos_teste, "2026-12-17")

print("=== QUANTIDADE RETIRADA POR LOTE ===")
for lote_id, qtd in resultado["retiradas"].items():
  print(f"  {lote_id}: {qtd}")

print("\n=== SALDOS FINAIS ===")
for lote in resultado["saldos_finais"]:
  print(
      f"  {lote['lote']} ({lote['produto']}, val. {lote['validade']}): {lote['saldo']}"
  )

print("\n=== LOTES VENCIDOS ===")
for lote in resultado["lotes_vencidos"]:
  print(
      f"  {lote['lote']} ({lote['produto']}, val. {lote['validade']}, saldo {lote['saldo']})"
  )

print("\n=== PEDIDOS RECUSADOS ===")
for num_pedido, motivo in resultado["recusados"]:
  print(f"  Pedido {num_pedido}: {motivo}")