from datetime import date, datetime, time
import json


def _texto_nao_vazio(valor):
  return isinstance(valor, str) and bool(valor.strip())


def _dias_no_mes(ano, mes):
  if mes in (1, 3, 5, 7, 8, 10, 12):
    return 31
  if mes in (4, 6, 9, 11):
    return 30
  if mes == 2:
    bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
    return 29 if bissexto else 28
  return 0


def parse_data_iso(texto):
  if not isinstance(texto, str):
    return None
  partes = texto.split("-")
  if len(partes) != 3:
    return None
  ano_s, mes_s, dia_s = partes
  if (
      len(ano_s) != 4
      or len(mes_s) != 2
      or len(dia_s) != 2
      or not ano_s.isdigit()
      or not mes_s.isdigit()
      or not dia_s.isdigit()
  ):
    return None
  ano = int(ano_s)
  mes = int(mes_s)
  dia = int(dia_s)
  if ano < 1 or mes < 1 or mes > 12:
    return None
  max_dia = _dias_no_mes(ano, mes)
  if dia < 1 or dia > max_dia:
    return None
  return date(ano, mes, dia)


def parse_hora_hm(texto):
  if not isinstance(texto, str):
    return None
  partes = texto.split(":")
  if len(partes) != 2:
    return None
  hora_s, min_s = partes
  if (
      len(hora_s) != 2
      or len(min_s) != 2
      or not hora_s.isdigit()
      or not min_s.isdigit()
  ):
    return None
  hora = int(hora_s)
  minuto = int(min_s)
  if hora < 0 or hora > 23 or minuto < 0 or minuto > 59:
    return None
  return time(hora, minuto)


def _ha_conflito_intervalo(inicio_a, fim_a, inicio_b, fim_b):
  # Intervalos são [inicio, fim): fim não pertence ao intervalo.
  # Dois intervalos se sobrepõem se inicio_a < fim_b e inicio_b < fim_a.
  return inicio_a < fim_b and inicio_b < fim_a


def validar_reserva_dict(item):
  if not isinstance(item, dict):
    return None, "Reserva deve ser um objeto."

  campos = {"codigo", "sala", "data", "inicio", "fim"}
  if not campos.issubset(item.keys()):
    return None, "Reserva sem campos obrigatórios (codigo, sala, data, inicio, fim)."

  codigo = item["codigo"]
  sala = item["sala"]
  data_str = item["data"]
  inicio_str = item["inicio"]
  fim_str = item["fim"]

  if not _texto_nao_vazio(codigo):
    return None, "Código da reserva deve ser texto não vazio."

  if not _texto_nao_vazio(sala):
    return None, "Nome da sala deve ser texto não vazio."

  dt_data = parse_data_iso(data_str)
  if dt_data is None:
    return None, f"Data inválida '{data_str}' (use AAAA-MM-DD)."

  hr_inicio = parse_hora_hm(inicio_str)
  hr_fim = parse_hora_hm(fim_str)
  if hr_inicio is None or hr_fim is None:
    return None, "Horários inválidos (use HH:MM)."

  dt_inicio = datetime.combine(dt_data, hr_inicio)
  dt_fim = datetime.combine(dt_data, hr_fim)

  if dt_inicio.date() != dt_fim.date():
    return None, "Início e fim devem pertencer ao mesmo dia."

  if not (dt_inicio < dt_fim):
    return None, "Horário de início deve ser anterior ao horário de fim."

  return {
      "codigo": codigo.strip(),
      "sala": sala.strip(),
      "data": dt_data.isoformat(),
      "inicio": hr_inicio.strftime("%H:%M"),
      "fim": hr_fim.strftime("%H:%M"),
      "_inicio_dt": dt_inicio,
      "_fim_dt": dt_fim,
  }, None


def _ordenar_reservas_por_inicio(reservas):
  ordenada = list(reservas)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      a = ordenada[i]
      b = ordenada[j]
      if b["_inicio_dt"] < a["_inicio_dt"] or (
          b["_inicio_dt"] == a["_inicio_dt"] and b["_fim_dt"] < a["_fim_dt"]
      ):
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def _validar_colecao_reservas(lista_raw):
  if not isinstance(lista_raw, list):
    return None, "Estrutura de reservas deve ser uma lista."

  validadas = []
  codigos_vistos = set()

  for indice, item in enumerate(lista_raw):
    reserva, erro = validar_reserva_dict(item)
    if erro is not None:
      return None, f"Item {indice}: {erro}"

    cod = reserva["codigo"]
    if cod in codigos_vistos:
      return None, f"Código de reserva duplicado: '{cod}'."

    for existente in validadas:
      if (
          existente["sala"] == reserva["sala"]
          and existente["data"] == reserva["data"]
          and _ha_conflito_intervalo(
              existente["_inicio_dt"],
              existente["_fim_dt"],
              reserva["_inicio_dt"],
              reserva["_fim_dt"],
          )
      ):
        return (
            None,
            f"Conflito entre '{existente['codigo']}' ({existente['inicio']}-{existente['fim']}) "
            f"e '{reserva['codigo']}' ({reserva['inicio']}-{reserva['fim']}) "
            f"na sala '{reserva['sala']}' em {reserva['data']}.",
        )

    codigos_vistos.add(cod)
    validadas.append(reserva)

  return validadas, None


class AgendaSalas:
  def __init__(self):
    self.reservas = []

  def _buscar_indice_codigo(self, codigo):
    alvo = codigo.strip()
    for i, r in enumerate(self.reservas):
      if r["codigo"] == alvo:
        return i
    return -1

  def cadastrar(self, reserva_dict):
    nova, erro = validar_reserva_dict(reserva_dict)
    if erro is not None:
      return False, erro

    if self._buscar_indice_codigo(nova["codigo"]) != -1:
      return False, f"Já existe reserva com código '{nova['codigo']}'."

    for existente in self.reservas:
      if (
          existente["sala"] == nova["sala"]
          and existente["data"] == nova["data"]
          and _ha_conflito_intervalo(
              existente["_inicio_dt"],
              existente["_fim_dt"],
              nova["_inicio_dt"],
              nova["_fim_dt"],
          )
      ):
        return (
            False,
            f"Conflito na sala '{nova['sala']}' em {nova['data']} com reserva "
            f"'{existente['codigo']}' ({existente['inicio']}-{existente['fim']}).",
        )

    self.reservas.append(nova)
    return True, f"Reserva '{nova['codigo']}' cadastrada."

  def cancelar(self, codigo):
    if not _texto_nao_vazio(codigo):
      return False, "Informe um código de reserva válido."

    idx = self._buscar_indice_codigo(codigo)
    if idx == -1:
      return False, f"Código '{codigo.strip()}' não encontrado para cancelamento."

    removida = self.reservas.pop(idx)
    return True, f"Reserva '{removida['codigo']}' cancelada."

  def consultar(self, sala, data_str):
    if not _texto_nao_vazio(sala):
      return None, "Nome da sala inválido."
    dt_data = parse_data_iso(data_str)
    if dt_data is None:
      return None, "Data de consulta inválida (use AAAA-MM-DD)."

    sala_limpa = sala.strip()
    data_iso = dt_data.isoformat()
    filtradas = [
        r for r in self.reservas if r["sala"] == sala_limpa and r["data"] == data_iso
    ]
    return _ordenar_reservas_por_inicio(filtradas), None

  def salvar_json(self, caminho):
    if not _texto_nao_vazio(caminho):
      return False, "Caminho de arquivo inválido para gravação."

    serializavel = []
    for r in self.reservas:
      serializavel.append({
          "codigo": r["codigo"],
          "sala": r["sala"],
          "data": r["data"],
          "inicio": r["inicio"],
          "fim": r["fim"],
      })

    try:
      with open(caminho, "w", encoding="utf-8") as arq:
        json.dump(serializavel, arq, ensure_ascii=False, indent=2)
    except OSError as exc:
      return False, f"Falha ao gravar arquivo '{caminho}': {exc}."

    return True, f"Agenda gravada em '{caminho}'."

  def carregar_json(self, caminho):
    if not _texto_nao_vazio(caminho):
      return False, "Caminho de arquivo inválido para carregamento."

    try:
      with open(caminho, "r", encoding="utf-8") as arq:
        dados_temp = json.load(arq)
    except OSError as exc:
      return False, f"Falha ao abrir arquivo '{caminho}': {exc}."
    except json.JSONDecodeError as exc:
      return False, f"JSON malformado em '{caminho}': {exc}."

    reservas_temp, erro = _validar_colecao_reservas(dados_temp)
    if erro is not None:
      return False, f"Carga rejeitada (estado preservado): {erro}"

    self.reservas = reservas_temp
    return True, f"Agenda carregada de '{caminho}' ({len(self.reservas)} reservas)."


def mostrar_consulta(agenda, sala, data_str):
  itens, erro = agenda.consultar(sala, data_str)
  print(f"\nConsulta -> Sala '{sala}' em {data_str}:")
  if erro is not None:
    print(f"  Erro: {erro}")
    return
  if not itens:
    print("  Nenhuma reserva.")
    return
  for r in itens:
    print(f"  {r['inicio']} - {r['fim']} | código: {r['codigo']}")


# --- Demonstração ---
agenda = AgendaSalas()

# Base: reserva das 09:00 às 11:00 na Sala A em 2026-12-20
ok, msg = agenda.cadastrar(
    {"codigo": "R1", "sala": "Sala A", "data": "2026-12-20", "inicio": "09:00", "fim": "11:00"}
)
print("Cadastro R1:", ok, "-", msg)

# 1. Horários consecutivos (08:00-09:00 antes de 09:00-11:00 e 11:00-12:00 depois): permitidos
ok, msg = agenda.cadastrar(
    {"codigo": "R2", "sala": "Sala A", "data": "2026-12-20", "inicio": "08:00", "fim": "09:00"}
)
print("Consecutiva anterior (R2 08:00-09:00):", ok, "-", msg)

ok, msg = agenda.cadastrar(
    {"codigo": "R3", "sala": "Sala A", "data": "2026-12-20", "inicio": "11:00", "fim": "12:00"}
)
print("Consecutiva posterior (R3 11:00-12:00):", ok, "-", msg)

# 2. Sobreposição parcial (10:30-11:30 invade R1 e R3): bloqueada
ok, msg = agenda.cadastrar(
    {"codigo": "R4", "sala": "Sala A", "data": "2026-12-20", "inicio": "10:30", "fim": "11:30"}
)
print("Sobreposição parcial (R4 10:30-11:30):", ok, "-", msg)

# 3. Intervalo dentro de outro (09:30-10:00 dentro de R1 09:00-11:00): bloqueada
ok, msg = agenda.cadastrar(
    {"codigo": "R5", "sala": "Sala A", "data": "2026-12-20", "inicio": "09:30", "fim": "10:00"}
)
print("Intervalo contido (R5 09:30-10:00):", ok, "-", msg)

mostrar_consulta(agenda, "Sala A", "2026-12-20")

# Grava estado válido no arquivo JSON
arquivo_agenda = "agenda_salas_teste.json"
ok_save, msg_save = agenda.salvar_json(arquivo_agenda)
print("\nGravação:", ok_save, "-", msg_save)

# 4. Carga inválida: arquivo com conflito interno entre reservas
with open("agenda_invalida_teste.json", "w", encoding="utf-8") as f:
  json.dump(
      [
          {"codigo": "X1", "sala": "Sala B", "data": "2026-12-21", "inicio": "14:00", "fim": "16:00"},
          {"codigo": "X2", "sala": "Sala B", "data": "2026-12-21", "inicio": "15:00", "fim": "17:00"},
      ],
      f,
      ensure_ascii=False,
      indent=2,
  )

codigos_antes = [r["codigo"] for r in agenda.reservas]
ok_load, msg_load = agenda.carregar_json("agenda_invalida_teste.json")
codigos_depois = [r["codigo"] for r in agenda.reservas]
print("\nTentativa de carga inválida:", ok_load, "-", msg_load)
print("Reservas em memória antes/depois:", codigos_antes, "->", codigos_depois)

# Teste de cancelamento
ok_canc, msg_canc = agenda.cancelar("R2")
print("\nCancelamento R2:", ok_canc, "-", msg_canc)
ok_canc_inv, msg_canc_inv = agenda.cancelar("INEXISTENTE")
print("Cancelamento código inexistente:", ok_canc_inv, "-", msg_canc_inv)
mostrar_consulta(agenda, "Sala A", "2026-12-20")