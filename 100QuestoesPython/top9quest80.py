
def fib_iterativo(n):
  if n == 0:
    return 0, 0
  if n == 1:
    return 1, 0

  anterior, atual = 0, 1
  iteracoes = 0

  for _ in range(2, n + 1):
    anterior, atual = atual, anterior + atual
    iteracoes += 1

  return atual, iteracoes



def fib_recursivo(n, contador):
  contador[0] += 1  

  if n == 0:
    return 0
  if n == 1:
    return 1

  return fib_recursivo(n - 1, contador) + fib_recursivo(n - 2, contador)


for n in (5, 10, 20):
  val_a, it_a = fib_iterativo(n)
  chamadas_b = [0]
  val_b = fib_recursivo(n, chamadas_b)

  print(f"n = {n}:")
  print(f"  Versão A -> resultado = {val_a} | iterações = {it_a}")
  print(
      f"  Versão B -> resultado = {val_b} | chamadas de função = {chamadas_b[0]}"
  )