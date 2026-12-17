def _eh_inteiro_nao_negativo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor >= 0


def validar_labirinto(grade):
  if not isinstance(grade, list) or len(grade) == 0 or len(grade) > 30:
    return False, "A grade deve ter de 1 a 30 linhas.", None, None

  largura = len(grade[0])
  if largura == 0 or largura > 30:
    return False, "Cada linha deve ter de 1 a 30 colunas.", None, None

  simbolos_validos = {".", "#", "I", "D"}
  inicio = None
  destino = None
  contagem_i = 0
  contagem_d = 0

  for r in range(len(grade)):
    linha = grade[r]
    if not isinstance(linha, list) or len(linha) != largura:
      return False, f"Linha {r + 1} tem tamanho incompatível com a grade.", None, None

    for c in range(largura):
      celula = linha[c]
      if not isinstance(celula, str) or celula not in simbolos_validos:
        return (
            False,
            f"Símbolo desconhecido na posição ({r + 1}, {c + 1}): {celula!r}.",
            None,
            None,
        )
      if celula == "I":
        contagem_i += 1
        inicio = (r, c)
      elif celula == "D":
        contagem_d += 1
        destino = (r, c)

  if contagem_i != 1 or contagem_d != 1:
    return (
        False,
        "O labirinto deve conter exatamente um 'I' e um 'D'.",
        None,
        None,
    )

  return True, None, inicio, destino


def resolver_labirinto(grade):
  valido, erro, inicio, destino = validar_labirinto(grade)
  if not valido:
    return {
        "valido": False,
        "erro": erro,
        "alcancavel": False,
        "passos": 0,
        "caminho": [],
    }

  total_linhas = len(grade)
  total_colunas = len(grade[0])

  if inicio == destino:
    return {
        "valido": True,
        "erro": None,
        "alcancavel": True,
        "passos": 0,
        "caminho": [(inicio[0] + 1, inicio[1] + 1)],
    }

  fila = [inicio]
  indice_fila = 0
  visitados = {inicio}
  pai = {inicio: None}

  direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
  encontrou = False

  while indice_fila < len(fila):
    atual_r, atual_c = fila[indice_fila]
    indice_fila += 1

    if (atual_r, atual_c) == destino:
      encontrou = True
      break

    for dr, dc in direcoes:
      prox_r = atual_r + dr
      prox_c = atual_c + dc

      if prox_r < 0 or prox_r >= total_linhas or prox_c < 0 or prox_c >= total_colunas:
        continue

      prox = (prox_r, prox_c)
      if prox in visitados:
        continue

      if grade[prox_r][prox_c] == "#":
        continue

      visitados.add(prox)
      pai[prox] = (atual_r, atual_c)
      fila.append(prox)

  if not encontrou:
    return {
        "valido": True,
        "erro": None,
        "alcancavel": False,
        "passos": 0,
        "caminho": [],
    }

  caminho_0_based = []
  atual = destino
  while atual is not None:
    caminho_0_based.append(atual)
    atual = pai[atual]

  caminho_0_based.reverse()
  caminho_1_based = [(r + 1, c + 1) for r, c in caminho_0_based]
  passos = len(caminho_1_based) - 1

  return {
      "valido": True,
      "erro": None,
      "alcancavel": True,
      "passos": passos,
      "caminho": caminho_1_based,
  }


def exibir_resultado(resultado):
  if not resultado["valido"]:
    print(f"Entrada inválida: {resultado['erro']}")
    return

  if not resultado["alcancavel"]:
    print("Não há caminho possível do início ('I') ao destino ('D').")
    return

  coords_formatadas = " -> ".join(f"({r}, {c})" for r, c in resultado["caminho"])
  print(f"Quantidade de passos: {resultado['passos']}")
  print(f"Caminho (linha, coluna): {coords_formatadas}")


labirinto_exemplo = [
    ["I", ".", "#", ".", "."],
    [".", ".", "#", ".", "#"],
    ["#", ".", ".", ".", "."],
    ["#", "#", "#", ".", "D"],
]

exibir_resultado(resolver_labirinto(labirinto_exemplo))

labirinto_sem_saida = [
    ["I", ".", "#"],
    ["#", "#", "#"],
    [".", ".", "D"],
]

exibir_resultado(resolver_labirinto(labirinto_sem_saida))