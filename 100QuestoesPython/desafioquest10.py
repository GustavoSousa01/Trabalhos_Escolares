from datetime import date, timedelta
import json


def _eh_inteiro_positivo(valor):
  return not isinstance(valor, bool) and isinstance(valor, int) and valor > 0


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


def parse_data_iso(texto_data):
  if not isinstance(texto_data, str):
    return None
  partes = texto_data.split("-")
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


def calcular_multa_reais(data_emprestimo, data_encerramento):
  vencimento = data_emprestimo + timedelta(days=7)
  if data_encerramento <= vencimento:
    return 0, 0, vencimento
  dias_atraso = (data_encerramento - vencimento).days
  multa_reais = dias_atraso * 2
  return dias_atraso, multa_reais, vencimento


def _ordenar_ranking_livros(itens):
  ordenada = list(itens)
  n = len(ordenada)
  for i in range(n):
    for j in range(i + 1, n):
      a = ordenada[i]
      b = ordenada[j]
      if b["total_emprestimos"] > a["total_emprestimos"] or (
          b["total_emprestimos"] == a["total_emprestimos"]
          and b["codigo"] < a["codigo"]
      ):
        ordenada[i], ordenada[j] = ordenada[j], ordenada[i]
  return ordenada


def _validar_e_montar_estado(dados_raw):
  if not isinstance(dados_raw, dict):
    return None, "Raiz do JSON deve ser um objeto."

  chaves_raiz = {"livros", "leitores", "emprestimos"}
  if not chaves_raiz.issubset(dados_raw.keys()):
    return None, "JSON deve conter 'livros', 'leitores' e 'emprestimos'."

  livros_raw = dados_raw["livros"]
  leitores_raw = dados_raw["leitores"]
  emprestimos_raw = dados_raw["emprestimos"]

  if (
      not isinstance(livros_raw, list)
      or not isinstance(leitores_raw, list)
      or not isinstance(emprestimos_raw, list)
  ):
    return None, "'livros', 'leitores' e 'emprestimos' devem ser listas."

  livros = {}
  for idx, item in enumerate(livros_raw):
    if not isinstance(item, dict):
      return None, f"Livro na posição {idx} deve ser objeto."
    if not {"codigo", "titulo", "quantidade_total"}.issubset(item.keys()):
      return None, f"Livro na posição {idx} sem campos obrigatórios."
    cod = item["codigo"]
    titulo = item["titulo"]
    qtd_total = item["quantidade_total"]
    if not _texto_nao_vazio(cod):
      return None, f"Livro na posição {idx} com código inválido."
    cod_limpo = cod.strip()
    if cod_limpo in livros:
      return None, f"Código de livro duplicado: '{cod_limpo}'."
    if not _texto_nao_vazio(titulo):
      return None, f"Livro '{cod_limpo}' com título vazio."
    if not _eh_inteiro_positivo(qtd_total):
      return None, f"Livro '{cod_limpo}' com quantidade_total inválida."
    livros[cod_limpo] = {
        "codigo": cod_limpo,
        "titulo": titulo.strip(),
        "quantidade_total": qtd_total,
    }

  leitores = {}
  for idx, item in enumerate(leitores_raw):
    if not isinstance(item, dict):
      return None, f"Leitor na posição {idx} deve ser objeto."
    if not {"matricula", "nome"}.issubset(item.keys()):
      return None, f"Leitor na posição {idx} sem campos obrigatórios."
    mat = item["matricula"]
    nome = item["nome"]
    if not _texto_nao_vazio(mat):
      return None, f"Leitor na posição {idx} com matrícula inválida."
    mat_limpa = mat.strip()
    if mat_limpa in leitores:
      return None, f"Matrícula de leitor duplicada: '{mat_limpa}'."
    if not _texto_nao_vazio(nome):
      return None, f"Leitor '{mat_limpa}' com nome vazio."
    leitores[mat_limpa] = {
        "matricula": mat_limpa,
        "nome": nome.strip(),
    }

  emprestimos = []
  ids_emp = set()
  ativos_por_livro = {}
  ativos_por_leitor = {}

  for idx, item in enumerate(emprestimos_raw):
    if not isinstance(item, dict):
      return None, f"Empréstimo na posição {idx} deve ser objeto."
    campos_emp = {"id", "livro", "leitor", "data_emprestimo", "data_devolucao"}
    if not campos_emp.issubset(item.keys()):
      return None, f"Empréstimo na posição {idx} sem campos obrigatórios."

    eid = item["id"]
    cod_livro = item["livro"]
    mat_leitor = item["leitor"]
    dt_emp_s = item["data_emprestimo"]
    dt_dev_s = item["data_devolucao"]

    if not _texto_nao_vazio(eid):
      return None, f"Empréstimo na posição {idx} com id inválido."
    eid_limpo = eid.strip()
    if eid_limpo in ids_emp:
      return None, f"Identificador de empréstimo duplicado: '{eid_limpo}'."
    ids_emp.add(eid_limpo)

    if not _texto_nao_vazio(cod_livro) or cod_livro.strip() not in livros:
      return None, f"Empréstimo '{eid_limpo}' referencia livro inexistente."
    livro_limpo = cod_livro.strip()

    if not _texto_nao_vazio(mat_leitor) or mat_leitor.strip() not in leitores:
      return None, f"Empréstimo '{eid_limpo}' referencia leitor inexistente."
    leitor_limpo = mat_leitor.strip()

    dt_emp = parse_data_iso(dt_emp_s)
    if dt_emp is None:
      return None, f"Empréstimo '{eid_limpo}' com data_emprestimo inválida."

    if dt_dev_s is None:
      dt_dev = None
    else:
      dt_dev = parse_data_iso(dt_dev_s)
      if dt_dev is None:
        return None, f"Empréstimo '{eid_limpo}' com data_devolucao inválida."
      if dt_dev < dt_emp:
        return (
            None,
            f"Empréstimo '{eid_limpo}' tem devolução anterior ao empréstimo.",
        )

    if dt_dev is None:
      ativos_por_livro[livro_limpo] = ativos_por_livro.get(livro_limpo, 0) + 1
      ativos_por_leitor[leitor_limpo] = ativos_por_leitor.get(leitor_limpo, 0) + 1
      if ativos_por_livro[livro_limpo] > livros[livro_limpo]["quantidade_total"]:
        return (
            None,
            f"Empréstimo '{eid_limpo}' excede exemplares do livro '{livro_limpo}'.",
        )
      if ativos_por_leitor[leitor_limpo] >= 3:
        return (
            None,
            f"Leitor '{leitor_limpo}' excede limite de empréstimos ativos na carga.",
        )

    emprestimos.append({
        "id": eid_limpo,
        "livro": livro_limpo,
        "leitor": leitor_limpo,
        "data_emprestimo": dt_emp,
        "data_devolucao": dt_dev,
    })

  return {
      "livros": livros,
      "leitores": leitores,
      "emprestimos": emprestimos,
  }, None


class SistemaBiblioteca:
  def __init__(self):
    self.livros = {}
    self.leitores = {}
    self.emprestimos = []

  def exemplares_disponiveis(self, codigo_livro):
    livro = self.livros.get(codigo_livro)
    if livro is None:
      return 0
    ativos = 0
    for emp in self.emprestimos:
      if emp["livro"] == codigo_livro and emp["data_devolucao"] is None:
        ativos += 1
    return livro["quantidade_total"] - ativos

  def emprestimos_ativos_leitor(self, matricula):
    total = 0
    for emp in self.emprestimos:
      if emp["leitor"] == matricula and emp["data_devolucao"] is None:
        total += 1
    return total

  def cadastrar_livro(self, codigo, titulo, quantidade_total):
    if not _texto_nao_vazio(codigo):
      return False, "Código do livro deve ser texto não vazio."
    cod = codigo.strip()
    if cod in self.livros:
      return False, f"Já existe livro com código '{cod}'."
    if not _texto_nao_vazio(titulo):
      return False, "Título do livro deve ser texto não vazio."
    if not _eh_inteiro_positivo(quantidade_total):
      return False, "Quantidade total deve ser inteiro positivo."

    self.livros[cod] = {
        "codigo": cod,
        "titulo": titulo.strip(),
        "quantidade_total": quantidade_total,
    }
    return True, f"Livro '{cod}' cadastrado."

  def cadastrar_leitor(self, matricula, nome):
    if not _texto_nao_vazio(matricula):
      return False, "Matrícula deve ser texto não vazio."
    mat = matricula.strip()
    if mat in self.leitores:
      return False, f"Já existe leitor com matrícula '{mat}'."
    if not _texto_nao_vazio(nome):
      return False, "Nome do leitor deve ser texto não vazio."

    self.leitores[mat] = {
        "matricula": mat,
        "nome": nome.strip(),
    }
    return True, f"Leitor '{mat}' cadastrado."

  def realizar_emprestimo(
      self, id_emprestimo, codigo_livro, matricula, data_referencia_str
  ):
    if not _texto_nao_vazio(id_emprestimo):
      return False, "Identificador de empréstimo inválido."
    eid = id_emprestimo.strip()
    for emp in self.emprestimos:
      if emp["id"] == eid:
        return False, f"Já existe empréstimo com id '{eid}'."

    if not _texto_nao_vazio(codigo_livro) or codigo_livro.strip() not in self.livros:
      return False, f"Livro '{codigo_livro}' não encontrado."
    cod = codigo_livro.strip()

    if not _texto_nao_vazio(matricula) or matricula.strip() not in self.leitores:
      return False, f"Leitor '{matricula}' não encontrado."
    mat = matricula.strip()

    dt_ref = parse_data_iso(data_referencia_str)
    if dt_ref is None:
      return False, "Data de referência inválida (use AAAA-MM-DD)."

    if self.exemplares_disponiveis(cod) <= 0:
      return False, f"Sem exemplar disponível para o livro '{cod}'."

    if self.emprestimos_ativos_leitor(mat) >= 3:
      return (
          False,
          f"Leitor '{mat}' já possui o limite de 3 empréstimos ativos.",
      )

    self.emprestimos.append({
        "id": eid,
        "livro": cod,
        "leitor": mat,
        "data_emprestimo": dt_ref,
        "data_devolucao": None,
    })
    return True, f"Empréstimo '{eid}' registrado em {dt_ref.isoformat()}."

  def registrar_devolucao(self, id_emprestimo, data_devolucao_str):
    if not _texto_nao_vazio(id_emprestimo):
      return False, "Identificador de empréstimo inválido."
    eid = id_emprestimo.strip()

    dt_dev = parse_data_iso(data_devolucao_str)
    if dt_dev is None:
      return False, "Data de devolução inválida (use AAAA-MM-DD)."

    alvo = None
    for emp in self.emprestimos:
      if emp["id"] == eid:
        alvo = emp
        break

    if alvo is None:
      return False, f"Empréstimo '{eid}' não encontrado."

    if alvo["data_devolucao"] is not None:
      return (
          False,
          f"Empréstimo '{eid}' já foi encerrado em {alvo['data_devolucao'].isoformat()}.",
      )

    if dt_dev < alvo["data_emprestimo"]:
      return (
          False,
          f"Data de devolução ({dt_dev.isoformat()}) anterior ao empréstimo ({alvo['data_emprestimo'].isoformat()}).",
      )

    alvo["data_devolucao"] = dt_dev
    dias_atraso, multa, vencimento = calcular_multa_reais(
        alvo["data_emprestimo"], dt_dev
    )
    return (
        True,
        f"Devolução de '{eid}' em {dt_dev.isoformat()} (vencimento {vencimento.isoformat()}): "
        f"{dias_atraso} dia(s) de atraso, multa de R$ {multa}.",
    )

  def relatorio_ativos(self, data_referencia_str):
    dt_ref = parse_data_iso(data_referencia_str)
    if dt_ref is None:
      return None, "Data de referência inválida (use AAAA-MM-DD)."

    linhas = [f"=== EMPRÉSTIMOS ATIVOS (REF: {dt_ref.isoformat()}) ==="]
    encontrou = False
    for emp in self.emprestimos:
      if emp["data_devolucao"] is None:
        encontrou = True
        dias_atraso, multa, vencimento = calcular_multa_reais(
            emp["data_emprestimo"], dt_ref
        )
        linhas.append(
            f"  {emp['id']} | Livro: {emp['livro']} | Leitor: {emp['leitor']} | "
            f"Empréstimo: {emp['data_emprestimo'].isoformat()} | "
            f"Vencimento: {vencimento.isoformat()} | "
            f"Atraso: {dias_atraso}d | Multa: R$ {multa}"
        )
    if not encontrou:
      linhas.append("  Nenhum empréstimo ativo.")
    return "\n".join(linhas), None

  def relatorio_ranking_livros(self):
    contagens = {}
    for emp in self.emprestimos:
      cod = emp["livro"]
      contagens[cod] = contagens.get(cod, 0) + 1

    lista = []
    for cod, livro in self.livros.items():
      lista.append({
          "codigo": cod,
          "titulo": livro["titulo"],
          "total_emprestimos": contagens.get(cod, 0),
      })

    ordenados = _ordenar_ranking_livros(lista)
    linhas = ["=== RANKING DE LIVROS POR EMPRÉSTIMOS REALIZADOS ==="]
    if not ordenados:
      linhas.append("  Nenhum livro cadastrado.")
    else:
      for item in ordenados:
        linhas.append(
            f"  {item['codigo']} - {item['titulo']}: {item['total_emprestimos']} empréstimo(s)"
        )
    return "\n".join(linhas)

  def salvar_json(self, caminho):
    if not _texto_nao_vazio(caminho):
      return False, "Caminho de arquivo inválido."

    payload = {
        "livros": [
            {
                "codigo": l["codigo"],
                "titulo": l["titulo"],
                "quantidade_total": l["quantidade_total"],
            }
            for l in self.livros.values()
        ],
        "leitores": [
            {
                "matricula": r["matricula"],
                "nome": r["nome"],
            }
            for r in self.leitores.values()
        ],
        "emprestimos": [
            {
                "id": e["id"],
                "livro": e["livro"],
                "leitor": e["leitor"],
                "data_emprestimo": e["data_emprestimo"].isoformat(),
                "data_devolucao": (
                    e["data_devolucao"].isoformat()
                    if e["data_devolucao"] is not None
                    else None
                ),
            }
            for e in self.emprestimos
        ],
    }

    try:
      with open(caminho, "w", encoding="utf-8") as arq:
        json.dump(payload, arq, ensure_ascii=False, indent=2)
    except OSError as exc:
      return False, f"Falha ao gravar '{caminho}': {exc}."

    return True, f"Dados gravados em '{caminho}'."

  def carregar_json(self, caminho):
    if not _texto_nao_vazio(caminho):
      return False, "Caminho de arquivo inválido."

    try:
      with open(caminho, "r", encoding="utf-8") as arq:
        dados_raw = json.load(arq)
    except OSError as exc:
      return False, f"Falha ao ler '{caminho}': {exc}."
    except json.JSONDecodeError as exc:
      return False, f"JSON inválido em '{caminho}': {exc}."

    novo_estado, erro = _validar_e_montar_estado(dados_raw)
    if erro is not None:
      return False, f"Carga rejeitada (estado preservado): {erro}"

    self.livros = novo_estado["livros"]
    self.leitores = novo_estado["leitores"]
    self.emprestimos = novo_estado["emprestimos"]
    return True, f"Estado carregado de '{caminho}'."


def executar_menu(sistema, arquivo_padrao="biblioteca_dados.json"):
  while True:
    print("\n=== MENU BIBLIOTECA ===")
    print("1. Cadastrar livro")
    print("2. Cadastrar leitor")
    print("3. Realizar empréstimo")
    print("4. Registrar devolução")
    print("5. Relatório de empréstimos ativos")
    print("6. Relatório de livros por empréstimos")
    print("7. Salvar em JSON")
    print("8. Carregar de JSON")
    print("0. Sair")

    opcao = input("Escolha uma opção: ").strip()
    if opcao == "0":
      break
    elif opcao == "1":
      cod = input("Código do livro: ")
      titulo = input("Título: ")
      qtd_s = input("Quantidade total: ").strip()
      if not qtd_s.isdigit():
        print("Quantidade inválida.")
        continue
      ok, msg = sistema.cadastrar_livro(cod, titulo, int(qtd_s))
      print(msg)
    elif opcao == "2":
      mat = input("Matrícula: ")
      nome = input("Nome: ")
      ok, msg = sistema.cadastrar_leitor(mat, nome)
      print(msg)
    elif opcao == "3":
      eid = input("ID do empréstimo: ")
      cod = input("Código do livro: ")
      mat = input("Matrícula do leitor: ")
      dt_ref = input("Data de referência (AAAA-MM-DD): ")
      ok, msg = sistema.realizar_emprestimo(eid, cod, mat, dt_ref)
      print(msg)
    elif opcao == "4":
      eid = input("ID do empréstimo: ")
      dt_dev = input("Data de devolução (AAAA-MM-DD): ")
      ok, msg = sistema.registrar_devolucao(eid, dt_dev)
      print(msg)
    elif opcao == "5":
      dt_ref = input("Data de referência (AAAA-MM-DD): ")
      rel, erro = sistema.relatorio_ativos(dt_ref)
      print(erro if erro is not None else rel)
    elif opcao == "6":
      print(sistema.relatorio_ranking_livros())
    elif opcao == "7":
      caminho = input(f"Arquivo [{arquivo_padrao}]: ").strip() or arquivo_padrao
      ok, msg = sistema.salvar_json(caminho)
      print(msg)
    elif opcao == "8":
      caminho = input(f"Arquivo [{arquivo_padrao}]: ").strip() or arquivo_padrao
      ok, msg = sistema.carregar_json(caminho)
      print(msg)
    else:
      print("Opção inválida.")


def rodar_bateria_testes():
  print("=== BATERIA DE TESTES (8+ CENÁRIOS) ===")
  bib = SistemaBiblioteca()

  # Teste 1: Cadastro de livros e leitores
  t1, m1 = bib.cadastrar_livro("L1", "Algoritmos", 1)
  bib.cadastrar_livro("L2", "Bancos de Dados", 3)
  bib.cadastrar_livro("L3", "Redes", 3)
  bib.cadastrar_livro("L4", "Sistemas Operacionais", 3)
  bib.cadastrar_leitor("M1", "Marina")
  bib.cadastrar_leitor("M2", "Rafael")
  print(f"T1 (Cadastros): {t1} -> {m1}")

  # Teste 2: Empréstimo válido e falta de exemplar
  bib.realizar_emprestimo("E1", "L1", "M1", "2026-12-01")
  t2, m2 = bib.realizar_emprestimo("E2", "L1", "M2", "2026-12-01")
  print(f"T2 (Falta de exemplar): {not t2} -> {m2}")

  # Teste 3: Limite de 3 empréstimos ativos por leitor
  bib.realizar_emprestimo("E3", "L2", "M1", "2026-12-01")
  bib.realizar_emprestimo("E4", "L3", "M1", "2026-12-01")
  t3, m3 = bib.realizar_emprestimo("E5", "L4", "M1", "2026-12-01")
  print(f"T3 (Limite 3 empréstimos ativos): {not t3} -> {m3}")

  # Teste 4: Devolução no vencimento (7 dias corridos) sem multa
  t4, m4 = bib.registrar_devolucao("E1", "2026-12-08")
  print(f"T4 (Devolução no vencimento): {t4} -> {m4}")

  # Teste 5: Devolução repetida bloqueada
  t5, m5 = bib.registrar_devolucao("E1", "2026-12-09")
  print(f"T5 (Devolução repetida): {not t5} -> {m5}")

  # Teste 6: Devolução com atraso e multa de R$ 2/dia após o vencimento
  t6, m6 = bib.registrar_devolucao("E3", "2026-12-11")
  print(f"T6 (Devolução atrasada em 3 dias = R$ 6): {t6} -> {m6}")

  # Teste 7: Relatório de empréstimos ativos até data de referência e ranking de livros
  rel_ativos, _ = bib.relatorio_ativos("2026-12-12")
  print(f"T7 (Ativos até 2026-12-12):\n{rel_ativos}")
  print(bib.relatorio_ranking_livros())

  # Teste 8: Persistência válida e carga inválida preservando memória e arquivo
  arq_ok = "teste_biblioteca_valida.json"
  arq_inv = "teste_biblioteca_invalida.json"
  bib.salvar_json(arq_ok)

  with open(arq_ok, "r", encoding="utf-8") as f_orig:
    conteudo_arquivo_antes = f_orig.read()

  with open(arq_inv, "w", encoding="utf-8") as f_inv:
    json.dump(
        {
            "livros": [{"codigo": "L1", "titulo": "Algoritmos", "quantidade_total": 1}],
            "leitores": [{"matricula": "M1", "nome": "Marina"}],
            "emprestimos": [
                {
                    "id": "E_BAD",
                    "livro": "L_INEXISTENTE",
                    "leitor": "M1",
                    "data_emprestimo": "2026-12-01",
                    "data_devolucao": None,
                }
            ],
        },
        f_inv,
    )

  qtd_emp_antes = len(bib.emprestimos)
  t8, m8 = bib.carregar_json(arq_inv)
  with open(arq_ok, "r", encoding="utf-8") as f_pos:
    conteudo_arquivo_depois = f_pos.read()

  print(
      f"T8 (Carga inválida preservou memória e arquivo): {not t8} -> {m8} | "
      f"Empréstimos mantidos: {len(bib.emprestimos) == qtd_emp_antes} | "
      f"Arquivo intacto: {conteudo_arquivo_antes == conteudo_arquivo_depois}"
  )


rodar_bateria_testes()