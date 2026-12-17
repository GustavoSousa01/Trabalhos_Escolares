def _eh_texto_nao_vazio(valor):
  return isinstance(valor, str) and bool(valor.strip())


def validar_alunos(alunos_raw):
  if not isinstance(alunos_raw, dict) or not alunos_raw:
    return None, "A base de alunos deve ser um dicionário não vazio."

  alunos_validos = {}
  for aluno_id, topicos in alunos_raw.items():
    if not _eh_texto_nao_vazio(aluno_id):
      return None, "Identificador de aluno inválido ou vazio."

    if not isinstance(topicos, (set, list, tuple)):
      return None, f"Tópicos do aluno '{aluno_id}' devem ser coleção de textos."

    conjunto_limpo = set()
    for topico in topicos:
      if not _eh_texto_nao_vazio(topico):
        return None, f"Tópico inválido ou vazio no aluno '{aluno_id}'."
      conjunto_limpo.add(topico.strip())

    alunos_validos[aluno_id.strip()] = conjunto_limpo

  return alunos_validos, None


def calcular_jaccard(topicos_a, topicos_b):
  uniao = topicos_a | topicos_b
  if not uniao:
    return 0.0
  intersecao = topicos_a & topicos_b
  return len(intersecao) / len(uniao)


def _ordenar_recomendacoes(candidatos):
  ordenada = list(candidatos)
  total = len(ordenada)
  for i in range(total):
    for j in range(i + 1, total):
      a = ordenada[i]
      b = ordenada[j]
      if b["pontuacao"] > a["pontuacao"] or (
          b["pontuacao"] == a["pontuacao"] and b["topico"] < a["topico"]
      ):
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def recomendar_topicos(alunos_raw, aluno_alvo_id, limite=3):
  alunos, erro_base = validar_alunos(alunos_raw)
  if erro_base is not None:
    return {"ok": False, "erro": erro_base}

  if not _eh_texto_nao_vazio(aluno_alvo_id):
    return {"ok": False, "erro": "Identificador do aluno-alvo inválido."}

  alvo_id = aluno_alvo_id.strip()
  if alvo_id not in alunos:
    return {"ok": False, "erro": f"Aluno '{alvo_id}' não encontrado na base."}

  topicos_alvo = alunos[alvo_id]
  similaridades_colegas = {}

  for outro_id, topicos_outro in alunos.items():
    if outro_id == alvo_id:
      continue
    similaridades_colegas[outro_id] = calcular_jaccard(topicos_alvo, topicos_outro)

  # Coleta tópicos ainda não estudados pelo aluno-alvo e presentes em algum colega
  acumulador = {}
  for outro_id, topicos_outro in alunos.items():
    if outro_id == alvo_id:
      continue
    sim = similaridades_colegas[outro_id]
    for topico in topicos_outro:
      if topico in topicos_alvo:
        continue
      if topico not in acumulador:
        acumulador[topico] = {
            "topico": topico,
            "pontuacao": 0.0,
            "parcelas": [],
        }
      acumulador[topico]["pontuacao"] += sim
      acumulador[topico]["parcelas"].append((outro_id, sim))

  positivos = []
  for item in acumulador.values():
    if item["pontuacao"] > 0.0:
      positivos.append(item)

  ordenados = _ordenar_recomendacoes(positivos)
  top_recomendacoes = ordenados[:limite]

  return {
      "ok": True,
      "erro": None,
      "aluno_alvo": alvo_id,
      "topicos_estudados": sorted(topicos_alvo),
      "similaridades": similaridades_colegas,
      "recomendacoes": top_recomendacoes,
  }


def exibir_recomendacao(resultado):
  if not resultado["ok"]:
    print(f"Erro: {resultado['erro']}")
    return

  alvo = resultado["aluno_alvo"]
  print(f"=== RECOMENDAÇÕES PARA '{alvo}' ===")
  print(f"Tópicos já estudados: {resultado['topicos_estudados']}")

  print("\nSemelhança de Jaccard com os colegas:")
  for colega_id, sim in resultado["similaridades"].items():
    print(f"  - {colega_id}: {sim:.4f}")

  print("\nSugestões de estudo:")
  if not resultado["recomendacoes"]:
    print("  Não há sugestão positiva disponível para este aluno.")
    return

  for pos, rec in enumerate(resultado["recomendacoes"], start=1):
    partes_parcelas = [
        f"{colega} ({valor:.4f})" for colega, valor in rec["parcelas"]
    ]
    soma_detalhada = " + ".join(partes_parcelas)
    print(
        f"  {pos}. {rec['topico']} | pontuação: {rec['pontuacao']:.4f} | parcelas: {soma_detalhada}"
    )


base_alunos = {
    "Ana": {"listas", "dicionarios", "conjuntos"},
    "Bruno": {"listas", "dicionarios", "recursao", "grafos"},
    "Carla": {"conjuntos", "ordenacao", "grafos"},
    "Diego": {"programacao_dinamica"},
    "Eva": set(),
}

# 1. Caso normal com recomendações e desempate alfabético
exibir_recomendacao(recomendar_topicos(base_alunos, "Ana"))
print()

# 2. Caso sem sugestão positiva (Diego não compartilha tópicos com colegas)
exibir_recomendacao(recomendar_topicos(base_alunos, "Diego"))
print()

# 3. Caso de aluno inexistente
exibir_recomendacao(recomendar_topicos(base_alunos, "Lucas"))