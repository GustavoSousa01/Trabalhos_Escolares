def _eh_inteiro_nao_negativo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor >= 0


def _eh_inteiro_positivo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor > 0


def _texto_nao_vazio(valor):
  return isinstance(valor, str) and bool(valor.strip())


def _ordenar_strings(itens):
  ordenada = list(itens)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      if ordenada[j] < ordenada[i]:
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def _ordenar_projetos_por_razao(projetos):
  ordenada = list(projetos)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      razao_i = ordenada[i]["beneficio"] / ordenada[i]["custo"]
      razao_j = ordenada[j]["beneficio"] / ordenada[j]["custo"]
      if razao_j > razao_i or (
          razao_j == razao_i and ordenada[j]["id"] < ordenada[i]["id"]
      ):
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def _e_melhor_candidato(
    novo_beneficio,
    novo_custo,
    novos_ids_ordenados,
    melhor_beneficio,
    melhor_custo,
    melhores_ids_ordenados,
):
  if novo_beneficio != melhor_beneficio:
    return novo_beneficio > melhor_beneficio
  if novo_custo != melhor_custo:
    return novo_custo < melhor_custo
  return novos_ids_ordenados < melhores_ids_ordenados


def validar_entrada_mochila(orcamento, projetos):
  if not _eh_inteiro_nao_negativo(orcamento):
    return None, "Orçamento deve ser um inteiro maior ou igual a 0 (sem bool)."

  if not isinstance(projetos, list) or len(projetos) > 20:
    return None, "Projetos deve ser uma lista com no máximo 20 itens."

  validados = []
  ids_vistos = set()

  for indice, item in enumerate(projetos):
    if not isinstance(item, dict):
      return None, f"Projeto na posição {indice} deve ser um objeto."

    campos = {"id", "custo", "beneficio"}
    if not campos.issubset(item.keys()):
      return None, f"Projeto na posição {indice} sem campos obrigatórios."

    pid = item["id"]
    if not _texto_nao_vazio(pid):
      return None, f"Projeto na posição {indice} com 'id' inválido ou vazio."

    pid_limpo = pid.strip()
    if pid_limpo in ids_vistos:
      return None, f"Identificador de projeto duplicado: '{pid_limpo}'."
    ids_vistos.add(pid_limpo)

    custo = item["custo"]
    if not _eh_inteiro_positivo(custo):
      return None, f"Custo do projeto '{pid_limpo}' deve ser inteiro positivo."

    beneficio = item["beneficio"]
    if not _eh_inteiro_nao_negativo(beneficio):
      return (
          None,
          f"Benefício do projeto '{pid_limpo}' deve ser inteiro não negativo.",
      )

    validados.append({
        "id": pid_limpo,
        "custo": custo,
        "beneficio": beneficio,
    })

  return validados, None


def selecionar_projetos_exato(orcamento, projetos):
  validados, erro = validar_entrada_mochila(orcamento, projetos)
  if erro is not None:
    return {"ok": False, "erro": erro}

  n = len(validados)
  melhor_beneficio = 0
  melhor_custo = 0
  melhores_ids = []
  escolhidos_atuais = []

  def buscar(idx, custo_atual, beneficio_atual):
    nonlocal melhor_beneficio, melhor_custo, melhores_ids

    if idx == n:
      ids_ordenados = _ordenar_strings(escolhidos_atuais)
      if _e_melhor_candidato(
          beneficio_atual,
          custo_atual,
          ids_ordenados,
          melhor_beneficio,
          melhor_custo,
          melhores_ids,
      ):
        melhor_beneficio = beneficio_atual
        melhor_custo = custo_atual
        melhores_ids = ids_ordenados
      return

    proj = validados[idx]
    novo_custo = custo_atual + proj["custo"]
    if novo_custo <= orcamento:
      escolhidos_atuais.append(proj["id"])
      buscar(idx + 1, novo_custo, beneficio_atual + proj["beneficio"])
      escolhidos_atuais.pop()

    buscar(idx + 1, custo_atual, beneficio_atual)

  buscar(0, 0, 0)

  return {
      "ok": True,
      "erro": None,
      "ids_selecionados": melhores_ids,
      "custo_total": melhor_custo,
      "beneficio_total": melhor_beneficio,
      "orcamento_restante": orcamento - melhor_custo,
  }


def selecionar_projetos_guloso_razao(orcamento, projetos):
  validados, erro = validar_entrada_mochila(orcamento, projetos)
  if erro is not None:
    return {"ok": False, "erro": erro}

  ordenados_razao = _ordenar_projetos_por_razao(validados)
  custo_total = 0
  beneficio_total = 0
  selecionados = []

  for proj in ordenados_razao:
    if custo_total + proj["custo"] <= orcamento:
      custo_total += proj["custo"]
      beneficio_total += proj["beneficio"]
      selecionados.append(proj["id"])

  return {
      "ok": True,
      "erro": None,
      "ids_selecionados": _ordenar_strings(selecionados),
      "custo_total": custo_total,
      "beneficio_total": beneficio_total,
      "orcamento_restante": orcamento - custo_total,
  }


def exibir_resultado(titulo, resultado):
  print(f"=== {titulo} ===")
  if not resultado["ok"]:
    print(f"Erro: {resultado['erro']}")
    return
  print(f"  IDs selecionados:   {resultado['ids_selecionados']}")
  print(f"  Custo total:        {resultado['custo_total']}")
  print(f"  Benefício total:    {resultado['beneficio_total']}")
  print(f"  Orçamento restante: {resultado['orcamento_restante']}")


