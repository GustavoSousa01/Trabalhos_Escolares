import json


def _eh_inteiro_nao_negativo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor >= 0


def _eh_inteiro_positivo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor > 0


def validar_contas(contas_raw):
  if not isinstance(contas_raw, list):
    return None, "O campo 'contas' deve ser uma lista."

  saldos = {}
  for indice, conta in enumerate(contas_raw):
    if not isinstance(conta, dict):
      return None, f"Conta na posição {indice} deve ser um objeto."

    if "id" not in conta or "saldo" not in conta:
      return None, f"Conta na posição {indice} sem 'id' ou 'saldo'."

    cid = conta["id"]
    if not isinstance(cid, str) or not cid.strip():
      return None, f"Conta na posição {indice} com 'id' inválido ou vazio."

    if cid in saldos:
      return None, f"Identificador de conta duplicado: '{cid}'."

    saldo = conta["saldo"]
    if not _eh_inteiro_nao_negativo(saldo):
      return (
          None,
          f"Saldo inicial inválido na conta '{cid}' (deve ser inteiro >= 0, sem bool).",
      )

    saldos[cid] = saldo

  return saldos, None


def auditar_transferencias_json(caminho_json):
  try:
    with open(caminho_json, "r", encoding="utf-8") as arquivo:
      dados = json.load(arquivo)
  except OSError as exc:
    return {
        "ok": False,
        "erro": f"Falha ao ler o arquivo '{caminho_json}': {exc}.",
        "decisoes": [],
        "saldos_finais": {},
        "total_inicial": 0,
        "total_final": 0,
    }
  except json.JSONDecodeError as exc:
    return {
        "ok": False,
        "erro": f"JSON inválido no arquivo '{caminho_json}': {exc}.",
        "decisoes": [],
        "saldos_finais": {},
        "total_inicial": 0,
        "total_final": 0,
    }

  if not isinstance(dados, dict):
    return {
        "ok": False,
        "erro": "Raiz do JSON deve ser um objeto com 'contas' e 'transferencias'.",
        "decisoes": [],
        "saldos_finais": {},
        "total_inicial": 0,
        "total_final": 0,
    }

  if "contas" not in dados or "transferencias" not in dados:
    return {
        "ok": False,
        "erro": "JSON deve conter 'contas' e 'transferencias'.",
        "decisoes": [],
        "saldos_finais": {},
        "total_inicial": 0,
        "total_final": 0,
    }

  saldos, erro_contas = validar_contas(dados["contas"])
  if erro_contas is not None:
    return {
        "ok": False,
        "erro": f"Contas inválidas: {erro_contas}",
        "decisoes": [],
        "saldos_finais": {},
        "total_inicial": 0,
        "total_final": 0,
    }

  transferencias_raw = dados["transferencias"]
  if not isinstance(transferencias_raw, list):
    total_fixo = sum(saldos.values())
    return {
        "ok": False,
        "erro": "O campo 'transferencias' deve ser uma lista.",
        "decisoes": [],
        "saldos_finais": dict(saldos),
        "total_inicial": total_fixo,
        "total_final": total_fixo,
    }

  total_inicial = sum(saldos.values())
  ids_vistos = set()
  decisoes = []

  for pos, transf in enumerate(transferencias_raw, start=1):
    if not isinstance(transf, dict):
      decisoes.append({
          "ordem": pos,
          "id": None,
          "aprovada": False,
          "motivo": "Transferência malformada (não é objeto).",
      })
      continue

    tid = transf.get("id")
    origem = transf.get("origem")
    destino = transf.get("destino")
    valor = transf.get("valor")

    if not isinstance(tid, str) or not tid.strip():
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Identificador inválido ou vazio.",
      })
      continue

    if tid in ids_vistos:
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Identificador duplicado.",
      })
      continue
    ids_vistos.add(tid)

    if not _eh_inteiro_positivo(valor):
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Valor deve ser inteiro positivo (maior que 0, sem bool).",
      })
      continue

    if not isinstance(origem, str) or not isinstance(destino, str):
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Contas de origem e destino devem ser textos.",
      })
      continue

    if origem not in saldos or destino not in saldos:
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Conta de origem ou destino inexistente.",
      })
      continue

    if origem == destino:
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": "Conta de origem e destino devem ser diferentes.",
      })
      continue

    if saldos[origem] < valor:
      decisoes.append({
          "ordem": pos,
          "id": tid,
          "aprovada": False,
          "motivo": f"Saldo insuficiente na origem '{origem}' (disponível: {saldos[origem]}, pedido: {valor}).",
      })
      continue

    saldos[origem] -= valor
    saldos[destino] += valor
    decisoes.append({
        "ordem": pos,
        "id": tid,
        "aprovada": True,
        "motivo": f"Aprovada: {valor} centavos de '{origem}' para '{destino}'.",
    })

  total_final = sum(saldos.values())

  return {
      "ok": True,
      "erro": None,
      "decisoes": decisoes,
      "saldos_finais": saldos,
      "total_inicial": total_inicial,
      "total_final": total_final,
  }


def imprimir_auditoria(resultado):
  if not resultado["ok"]:
    print(f"Auditoria interrompida: {resultado['erro']}")
    return

  print("=== DECISÕES DAS TRANSFERÊNCIAS ===")
  for item in resultado["decisoes"]:
    status = "APROVADA" if item["aprovada"] else "RECUSADA"
    print(f"  #{item['ordem']} [id={item['id']!r}] -> {status}: {item['motivo']}")

  print("\n=== SALDOS FINAIS (EM CENTAVOS) ===")
  for cid, saldo in resultado["saldos_finais"].items():
    print(f"  {cid}: {saldo}")

  print("\n=== CONFERÊNCIA DE TOTAIS ===")
  print(f"  Total inicial: {resultado['total_inicial']}")
  print(f"  Total final:   {resultado['total_final']}")
  if resultado["total_inicial"] == resultado["total_final"]:
    print("  Totais conferem: a soma do dinheiro no sistema permaneceu igual.")
  else:
    print("  Divergência detectada entre os totais inicial e final.")


carga_exemplo = {
    "contas": [
        {"id": "C1", "saldo": 1000},
        {"id": "C2", "saldo": 250},
        {"id": "C3", "saldo": 500},
    ],
    "transferencias": [
        {"id": "TX1", "origem": "C1", "destino": "C2", "valor": 300},
        {"id": "TX2", "origem": "C2", "destino": "C1", "valor": 999},
        {"id": "TX1", "origem": "C3", "destino": "C2", "valor": 100},
        {"id": "TX3", "origem": "C1", "destino": "C1", "valor": 50},
        {"id": "TX4", "origem": "C1", "destino": "C9", "valor": 50},
        {"id": "TX5", "origem": "C3", "destino": "C2", "valor": True},
        {"id": "TX6", "origem": "C3", "destino": "C2", "valor": 200},
    ],
}

with open("transferencias_teste.json", "w", encoding="utf-8") as f:
  json.dump(carga_exemplo, f, ensure_ascii=False, indent=2)

relatorio_auditoria = auditar_transferencias_json("transferencias_teste.json")
imprimir_auditoria(relatorio_auditoria)