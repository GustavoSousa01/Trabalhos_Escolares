def _eh_inteiro_valido(valor):
  
  return not isinstance(valor, bool) and isinstance(valor, int)


def _eh_numero_valido(valor):
  if isinstance(valor, bool) or not isinstance(valor, (int, float)):
    return False
  return valor == valor and valor != float("inf") and valor != float("-inf")


def validar_dados(capacidade_dia, atividades):
  if not _eh_inteiro_valido(capacidade_dia) or capacidade_dia < 0:
    return False, "A capacidade diária precisa ser um inteiro maior ou igual a 0."

  if not isinstance(atividades, list) or len(atividades) > 12:
    return False, "Informe uma lista com no máximo 12 atividades."

  ids_usados = set()
  for item in atividades:
    if not isinstance(item, dict):
      return False, "Cada atividade precisa ser um dicionário."

    campos_necessarios = {"id", "nome", "duracao", "prazo"}
    if not campos_necessarios.issubset(item.keys()):
      return False, "Atividade incompleta: faltam id, nome, duracao ou prazo."

    aid = item["id"]
    if not isinstance(aid, str) or not aid.strip() or aid in ids_usados:
      return False, "Cada atividade precisa ter um id textual único e não vazio."
    ids_usados.add(aid)

    nome = item["nome"]
    if not isinstance(nome, str) or not nome.strip():
      return False, f"O nome da atividade '{aid}' não pode ficar vazio."

    duracao = item["duracao"]
    if not _eh_inteiro_valido(duracao) or duracao <= 0:
      return False, f"A duração de '{aid}' deve ser um inteiro positivo."

    prazo = item["prazo"]
    if not _eh_inteiro_valido(prazo) or prazo < 1 or prazo > 7:
      return False, f"O prazo de '{aid}' deve ir de 1 a 7."

    if duracao > capacidade_dia:
      return (
          False,
          f"'{aid}' leva {duracao} min, mas o dia só comporta {capacidade_dia} min.",
      )

  return True, None


def montar_agenda_retrocesso(capacidade_dia, atividades):
  """Tenta encaixar cada atividade entre o dia 1 e o prazo usando retrocesso.

  Devolve (agenda, encontrou_solucao), onde `agenda` tem 7 listas (dias 1 a 7).
  """
  ok, _ = validar_dados(capacidade_dia, atividades)
  if not ok:
    return None, False


  fila = list(atividades)
  n = len(fila)
  for i in range(n):
    for j in range(i + 1, n):
      if fila[j]["prazo"] < fila[i]["prazo"]:
        fila[i], fila[j] = fila[j], fila[i]

  tempo_gasto = [0] * 7
  semana = [[] for _ in range(7)]

  def tentar(pos):
    if pos == n:
      return True

    atual = fila[pos]
    ultimo_dia_idx = atual["prazo"] - 1
    duracao = atual["duracao"]

    for dia in range(ultimo_dia_idx, -1, -1):
      if tempo_gasto[dia] + duracao <= capacidade_dia:
        tempo_gasto[dia] += duracao
        semana[dia].append(atual)

        if tentar(pos + 1):
          return True

        
        semana[dia].pop()
        tempo_gasto[dia] -= duracao

    return False

  if tentar(0):
    return semana, True
  return None, False


def agenda_gulosa(capacidade_dia, atividades):
  ok, _ = validar_dados(capacidade_dia, atividades)
  if not ok:
    return None, False

  tempo_gasto = [0] * 7
  semana = [[] for _ in range(7)]

  for atual in atividades:
    encaixou = False
    for dia in range(atual["prazo"]):
      if tempo_gasto[dia] + atual["duracao"] <= capacidade_dia:
        tempo_gasto[dia] += atual["duracao"]
        semana[dia].append(atual)
        encaixou = True
        break
    if not encaixou:
      return None, False

  return semana, True


def mostrar_agenda(titulo, capacidade_dia, semana, encontrou):
  print(f"\n--- {titulo} ---")
  if not encontrou or semana is None:
    print("Não foi possível montar uma agenda dentro das regras.")
    return

  for dia in range(7):
    tarefas = semana[dia]
    minutos = sum(t["duracao"] for t in tarefas)
    if not tarefas:
      print(f"Dia {dia + 1} ({minutos}/{capacidade_dia} min): livre")
    else:
      resumo = ", ".join(
          f"{t['nome']} [{t['id']}, {t['duracao']} min, até dia {t['prazo']}]"
          for t in tarefas
      )
      print(f"Dia {dia + 1} ({minutos}/{capacidade_dia} min): {resumo}")



capacidade = 50
tarefas_exemplo = [
    {"id": "T1", "nome": "Estudar matemática", "duracao": 25, "prazo": 2},
    {"id": "T2", "nome": "Ler capítulo", "duracao": 25, "prazo": 2},
    {"id": "T3", "nome": "Entregar resumo", "duracao": 25, "prazo": 1},
    {"id": "T4", "nome": "Revisar exercícios", "duracao": 25, "prazo": 1},
]

ag_gulosa, ok_gulosa = agenda_gulosa(capacidade, tarefas_exemplo)
mostrar_agenda(
    "Gulosa (primeiro dia livre na ordem da lista)",
    capacidade,
    ag_gulosa,
    ok_gulosa,
)

ag_retro, ok_retro = montar_agenda_retrocesso(capacidade, tarefas_exemplo)
mostrar_agenda(
    "Busca com retrocesso",
    capacidade,
    ag_retro,
    ok_retro,
)