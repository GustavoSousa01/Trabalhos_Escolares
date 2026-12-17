from datetime import datetime


def _eh_numero_finito_nao_bool(valor):
  if isinstance(valor, bool) or not isinstance(valor, (int, float)):
    return False
  if valor == float("inf") or valor == float("-inf") or valor != valor:
    return False
  return True


def _parse_instante_iso(texto):
  if not isinstance(texto, str):
    return None
  limpo = texto.strip()
  if len(limpo) != 19 or limpo[10] != "T":
    return None

  data_parte = limpo[:10]
  hora_parte = limpo[11:]

  partes_data = data_parte.split("-")
  partes_hora = hora_parte.split(":")
  if len(partes_data) != 3 or len(partes_hora) != 3:
    return None

  ano_s, mes_s, dia_s = partes_data
  hora_s, min_s, seg_s = partes_hora

  if (
      len(ano_s) != 4
      or len(mes_s) != 2
      or len(dia_s) != 2
      or len(hora_s) != 2
      or len(min_s) != 2
      or len(seg_s) != 2
      or not ano_s.isdigit()
      or not mes_s.isdigit()
      or not dia_s.isdigit()
      or not hora_s.isdigit()
      or not min_s.isdigit()
      or not seg_s.isdigit()
  ):
    return None

  ano = int(ano_s)
  mes = int(mes_s)
  dia = int(dia_s)
  hora = int(hora_s)
  minuto = int(min_s)
  segundo = int(seg_s)

  if mes < 1 or mes > 12 or dia < 1 or dia > 31:
    return None
  if hora < 0 or hora > 23 or minuto < 0 or minuto > 59 or segundo < 0 or segundo > 59:
    return None

  bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
  if mes == 2:
    max_dia = 29 if bissexto else 28
  elif mes in (4, 6, 9, 11):
    max_dia = 30
  else:
    max_dia = 31

  if dia > max_dia:
    return None

  dt = datetime(ano, mes, dia, hora, minuto, segundo)
  return dt


def _parse_temperatura_finita(texto):
  if not isinstance(texto, str):
    return None
  limpo = texto.strip()
  if not limpo:
    return None

  # Rejeita notações como nan, inf, infinity ou vírgula decimal fora do padrão com ponto
  minusculo = limpo.lower()
  if "nan" in minusculo or "inf" in minusculo:
    return None

  inicio = 0
  if limpo[0] in ("+", "-"):
    if len(limpo) == 1:
      return None
    inicio = 1

  corpo = limpo[inicio:]
  if corpo.count(".") > 1:
    return None

  sem_ponto = corpo.replace(".", "")
  if not sem_ponto or not sem_ponto.isdigit():
    return None

  valor = float(limpo)
  if not _eh_numero_finito_nao_bool(valor):
    return None
  return valor


def _ordenar_leituras_por_instante(leituras):
  ordenada = list(leituras)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      if ordenada[j]["dt"] < ordenada[i]["dt"]:
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def _ordenar_chaves_texto(chaves):
  ordenada = list(chaves)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      if ordenada[j] < ordenada[i]:
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def monitorar_sensores(caminho_csv, limite):
  if not _eh_numero_finito_nao_bool(limite):
    return {
        "ok": False,
        "erro": "Limite numérico inválido (deve ser número finito e não booleano).",
        "rejeicoes": [],
        "alertas_por_sensor": {},
    }

  limite_val = float(limite)

  try:
    with open(caminho_csv, "r", encoding="utf-8") as arq:
      linhas = arq.readlines()
  except OSError as exc:
    return {
        "ok": False,
        "erro": f"Falha ao abrir ou ler o arquivo '{caminho_csv}': {exc}.",
        "rejeicoes": [],
        "alertas_por_sensor": {},
    }

  if not linhas:
    return {
        "ok": False,
        "erro": "Arquivo CSV vazio (sem cabeçalho).",
        "rejeicoes": [],
        "alertas_por_sensor": {},
    }

  cabecalho = linhas[0].rstrip("\r\n").split(",")
  cabecalho_limpo = [col.strip() for col in cabecalho]
  if cabecalho_limpo != ["sensor", "instante", "temperatura"]:
    return {
        "ok": False,
        "erro": "Cabeçalho inválido; esperado 'sensor,instante,temperatura'.",
        "rejeicoes": [],
        "alertas_por_sensor": {},
    }

  rejeicoes = []
  vistos_sensor_instante = set()
  leituras_por_sensor = {}

  for num_linha, linha_bruta in enumerate(linhas[1:], start=2):
    linha = linha_bruta.rstrip("\r\n")
    if not linha.strip():
      rejeicoes.append((num_linha, "linha vazia ou apenas espaços"))
      continue

    partes = linha.split(",")
    if len(partes) != 3:
      rejeicoes.append((num_linha, f"quantidade de colunas inválida ({len(partes)})"))
      continue

    sensor = partes[0].strip()
    if not sensor:
      rejeicoes.append((num_linha, "identificador de sensor vazio"))
      continue

    instante_str = partes[1].strip()
    dt_instante = _parse_instante_iso(instante_str)
    if dt_instante is None:
      rejeicoes.append((num_linha, f"instante inválido ('{partes[1].strip()}')"))
      continue

    temp = _parse_temperatura_finita(partes[2])
    if temp is None:
      rejeicoes.append((num_linha, f"temperatura inválida ou não finita ('{partes[2].strip()}')"))
      continue

    chave_duplicata = (sensor, dt_instante.strftime("%Y-%m-%dT%H:%M:%S"))
    if chave_duplicata in vistos_sensor_instante:
      rejeicoes.append((
          num_linha,
          f"duplicata para sensor '{sensor}' no instante '{chave_duplicata[1]}' (mantida a primeira válida)",
      ))
      continue

    vistos_sensor_instante.add(chave_duplicata)

    if sensor not in leituras_por_sensor:
      leituras_por_sensor[sensor] = []

    leituras_por_sensor[sensor].append({
        "instante": chave_duplicata[1],
        "dt": dt_instante,
        "temperatura": temp,
    })

  alertas_por_sensor = {}
  sensores_ordenados = _ordenar_chaves_texto(leituras_por_sensor.keys())

  for sensor in sensores_ordenados:
    serie = _ordenar_leituras_por_instante(leituras_por_sensor[sensor])
    alertas = []
    alerta_aberto_idx = None
    medias_acima_consecutivas = 0

    for idx in range(len(serie)):
      if idx < 4:
        continue

      soma_5 = 0.0
      for k in range(idx - 4, idx + 1):
        soma_5 += serie[k]["temperatura"]
      media_5 = soma_5 / 5.0
      instante_atual = serie[idx]["instante"]

      if alerta_aberto_idx is None:
        if media_5 > limite_val:
          medias_acima_consecutivas += 1
          if medias_acima_consecutivas >= 3:
            alertas.append({
                "abertura": instante_atual,
                "fechamento": None,
            })
            alerta_aberto_idx = len(alertas) - 1
            medias_acima_consecutivas = 0
        else:
          medias_acima_consecutivas = 0
      else:
        if media_5 <= limite_val:
          alertas[alerta_aberto_idx]["fechamento"] = instante_atual
          alerta_aberto_idx = None
          medias_acima_consecutivas = 0