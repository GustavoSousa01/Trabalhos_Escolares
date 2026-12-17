while True:
  entrada = input("Digite um número inteiro: ")
  try:
    numero = int(entrada)
    break
  except ValueError:
    print("Entrada inválida! Digite apenas um número inteiro (ex.: 42).")

print(f"Número inteiro aceito: {numero}")