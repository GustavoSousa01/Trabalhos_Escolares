import json


def _eh_numero_finito_nao_bool(valor):
  if isinstance(valor, bool) or not isinstance(valor, (int, float)):
    return False
  if valor == float("inf") or valor == float("-inf") or valor != valor:
    return False
  return True


def _eh_inteiro_nao_bool(valor):
  return not isinstance(valor, bool) and isinstance(valor, int)


def carregar_estoque(caminho):
  """Lê um arquivo JSON e valida a estrutura de estoque sem os e sem try/except.

  Retorna (dados_validados, None) em caso de sucesso,
  ou (None, mensagem_erro) em caso de falha.
  """
  if not isinstance(caminho, str) or not caminho.strip():
    return None, "Caminho de arquivo inválido."

  with open(caminho, "r", encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

  if not conteudo.strip():
    return None, "Arquivo JSON vazio."

  dados = json.loads(conteudo)

  if not isinstance(dados, list):
    return None, "O conteúdo JSON deve ser uma lista de produtos."

  codigos_vistos = set()
  produtos_validados = []

  for indice, item in enumerate(dados):
    if not isinstance(item, dict):
      return None, f"Item na posição {indice} não é um objeto."

    chaves_obrigatorias = {"codigo", "preco", "quantidade"}
    if not chaves_obrigatorias.issubset(item.keys()):
      return None, f"Item na posição {indice} está sem campos obrigatórios."

    codigo = item["codigo"]
    if not isinstance(codigo, str) or not codigo.strip():
      return None, f"Item na posição {indice} tem código inválido ou vazio."

    if codigo in codigos_vistos:
      return None, f"Código duplicado encontrado: '{codigo}'."
    codigos_vistos.add(codigo)

    preco = item["preco"]
    if not _eh_numero_finito_nao_bool(preco) or preco < 0:
      return None, f"Preço inválido para o produto '{codigo}'."

    quantidade = item["quantidade"]
    if not _eh_inteiro_nao_bool(quantidade) or quantidade < 0:
      return None, f"Quantidade inválida para o produto '{codigo}'."

    produtos_validados.append({
        "codigo": codigo,
        "preco": float(preco),
        "quantidade": quantidade,
    })

  return produtos_validados, None



estoque_atual = [
    {"codigo": "P001", "preco": 15.0, "quantidade": 10},
]


with open("estoque_valido_temp.json", "w", encoding="utf-8") as f:
  json.dump(
      [
          {"codigo": "A10", "preco": 25.5, "quantidade": 4},
          {"codigo": "B20", "preco": 9.0, "quantidade": 12},
      ],
      f,
      ensure_ascii=False,
  )

with open("estoque_invalido_temp.json", "w", encoding="utf-8") as f:
  json.dump(
      [
          {"codigo": "A10", "preco": 25.5, "quantidade": 4},
          {"codigo": "A10", "preco": 12.0, "quantidade": 3},  
      ],
      f,
      ensure_ascii=False,
  )

print("Estoque inicial:", estoque_atual)


novos_dados, erro = carregar_estoque("estoque_valido_temp.json")
if erro is None:
  estoque_atual = novos_dados
  print("Carregamento válido aplicado. Estoque atual:", estoque_atual)
else:
  print("Falha:", erro)

novos_dados_inv, erro_inv = carregar_estoque("estoque_invalido_temp.json")
if erro_inv is None:
  estoque_atual = novos_dados_inv
else:
  print("Falha ao carregar arquivo inválido:", erro_inv)
  print("Estoque preservado em memória:", estoque_atual)