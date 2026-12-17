def tokenizar(expressao):
  if not isinstance(expressao, str):
    return None, "símbolo inválido: a expressão deve ser um texto."

  if not expressao.strip():
    return None, "expressão vazia: informe uma expressão aritmética."

  tokens = []
  i = 0
  n = len(expressao)

  while i < n:
    ch = expressao[i]

    if ch.isspace():
      i += 1
      continue

    if ch.isdigit():
      inicio = i
      while i < n and expressao[i].isdigit():
        i += 1
      tokens.append(("NUM", int(expressao[inicio:i])))
      continue

    if ch in ("+", "-", "*", "/"):
      tokens.append(("OP", ch))
      i += 1
      continue

    if ch == "(":
      tokens.append(("LPAREN", ch))
      i += 1
      continue

    if ch == ")":
      tokens.append(("RPAREN", ch))
      i += 1
      continue

    return None, f"símbolo inválido: caractere '{ch}' não permitido."

  if not tokens:
    return None, "expressão vazia: nenhum token válido encontrado."

  return tokens, None


def avaliar_expressao(expressao):
  tokens, erro_tok = tokenizar(expressao)
  if erro_tok is not None:
    return None, erro_tok

  pos = 0
  total = len(tokens)
  erro_calc = None

  def atual():
    if pos < total:
      return tokens[pos]
    return None

  def parse_expressao():
    nonlocal pos, erro_calc
    if erro_calc is not None:
      return 0.0

    tk = atual()
    if tk is None:
      erro_calc = "falta de operando: expressão incompleta."
      return 0.0

    if tk[0] == "OP" and tk[1] in ("+", "-", "*", "/"):
      erro_calc = f"falta de operando: operador '{tk[1]}' sem operando à esquerda."
      return 0.0

    if tk[0] == "RPAREN":
      erro_calc = "parênteses incompatíveis: ')' inesperado."
      return 0.0

    valor = parse_termo()
    if erro_calc is not None:
      return 0.0

    while True:
      tk = atual()
      if tk is not None and tk[0] == "OP" and tk[1] in ("+", "-"):
        op = tk[1]
        pos += 1
        if atual() is None:
          erro_calc = f"falta de operando: nada após o operador '{op}'."
          return 0.0
        direito = parse_termo()
        if erro_calc is not None:
          return 0.0
        if op == "+":
          valor = valor + direito
        else:
          valor = valor - direito
      else:
        break

    return valor

  def parse_termo():
    nonlocal pos, erro_calc
    if erro_calc is not None:
      return 0.0

    valor = parse_fator()
    if erro_calc is not None:
      return 0.0

    while True:
      tk = atual()
      if tk is not None and tk[0] == "OP" and tk[1] in ("*", "/"):
        op = tk[1]
        pos += 1
        if atual() is None:
          erro_calc = f"falta de operando: nada após o operador '{op}'."
          return 0.0
        direito = parse_fator()
        if erro_calc is not None:
          return 0.0
        if op == "*":
          valor = valor * direito
        else:
          if direito == 0:
            erro_calc = "divisão por zero: tentativa de dividir por zero."
            return 0.0
          valor = valor / direito
      else:
        break

    return valor

  def parse_fator():
    nonlocal pos, erro_calc
    if erro_calc is not None:
      return 0.0

    tk = atual()
    if tk is None:
      erro_calc = "falta de operando: esperado número ou '('."
      return 0.0

    tipo, lexema = tk

    if tipo == "NUM":
      pos += 1
      return float(lexema)

    if tipo == "LPAREN":
      pos += 1
      if atual() is not None and atual()[0] == "RPAREN":
        erro_calc = "falta de operando: parênteses vazios '()'."
        return 0.0

      sub_valor = parse_expressao()
      if erro_calc is not None:
        return 0.0

      fechamento = atual()
      if fechamento is None or fechamento[0] != "RPAREN":
        erro_calc = "parênteses incompatíveis: '(' sem ')' correspondente."
        return 0.0

      pos += 1
      return sub_valor

    if tipo == "OP":
      erro_calc = f"falta de operando: operador '{lexema}' em posição inválida."
      return 0.0

    if tipo == "RPAREN":
      erro_calc = "parênteses incompatíveis: ')' sem '(' correspondente."
      return 0.0

    erro_calc = f"símbolo inválido: '{lexema}'."
    return 0.0

  resultado = parse_expressao()
  if erro_calc is not None:
    return None, erro_calc

  if pos < total:
    restante = atual()
    if restante is not None and restante[0] == "RPAREN":
      return None, "parênteses incompatíveis: ')' extra na expressão."
    if restante is not None and restante[0] == "LPAREN":
      return (
          None,
          "falta de operando: multiplicação implícita não é aceita (ex.: 2(3+4)).",
      )
    return (
        None,
        f"falta de operando: elemento inesperado '{restante[1]}' sem operador.",
    )

  return resultado, None


def executar_testes():
  casos = [
      ("2 + 3 * 4", "Válida: precedência de * sobre +"),
      ("(2 + 3) * 4", "Válida: parênteses alterando prioridade"),
      ("20 - 6 - 3", "Válida: subtração da esquerda para a direita"),
      ("7 / 2", "Válida: resultado decimal"),
      ("3 - 10 + 2", "Válida: resultado intermediário e final negativo"),
      ("   ", "Erro: expressão vazia"),
      ("4 + $2", "Erro: símbolo inválido"),
      ("(1 + 2", "Erro: parênteses incompatíveis (não fechado)"),
      ("1 + 2)", "Erro: parênteses incompatíveis (fechado a mais)"),
      ("5 + * 2", "Erro: falta de operando"),
      ("2(3 + 4)", "Erro: multiplicação implícita rejeitada"),
      ("10 / (4 - 4)", "Erro: divisão por zero"),
  ]

  for expr, descricao in casos:
    valor, erro = avaliar_expressao(expr)
    if erro is not None:
      print(f"[{descricao}] {expr!r} -> ERRO: {erro}")
    else:
      if valor == int(valor):
        print(f"[{descricao}] {expr!r} -> {int(valor)}")
      else:
        print(f"[{descricao}] {expr!r} -> {valor}")


executar_testes()