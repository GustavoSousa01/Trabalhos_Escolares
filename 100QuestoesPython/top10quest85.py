import json


def ler_alunos(caminho):
  try:
    with open(caminho, "r", encoding="utf-8") as arquivo:
      return json.load(arquivo)
  except FileNotFoundError:
    print(f"[Erro] Arquivo não encontrado: '{caminho}'.")
    return None
  except json.JSONDecodeError:
    print(f"[Erro] JSON malformado ou inválido no arquivo: '{caminho}'.")
    return None


def exibir_alunos(registros):
  if registros is None:
    return
  print("Registros carregados:")
  for aluno in registros:
    print(f"  Matrícula: {aluno['matricula']} | Nome: {aluno['nome']}")


print("--- Teste 1: Arquivo válido ---")
dados_validos = ler_alunos("alunos.json")
exibir_alunos(dados_validos)

print("\n--- Teste 2: Caminho inexistente ---")
dados_inexistentes = ler_alunos("nao_existe.json")
exibir_alunos(dados_inexistentes)


arquivo_invalido = "alunos_quebrado.json"
with open(arquivo_invalido, "w", encoding="utf-8") as f:
  f.write('[{"matricula": "2026001", "nome": "Ana"')  

print("\n--- Teste 3: JSON malformado ---")
dados_invalidos = ler_alunos(arquivo_invalido)
exibir_alunos(dados_invalidos)