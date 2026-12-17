def busca_sequencial(lista, alvo):
 
  consultas = 0
  for i in range(len(lista)):
    consultas += 1
    if lista[i] == alvo:
      return i, consultas
  return -1, consultas


def busca_binaria(lista, alvo):
  
  esquerda = 0
  direita = len(lista) - 1
  consultas = 0

  while esquerda <= direita:
    meio = (esquerda + direita) // 2
    consultas += 1
    candidato = lista[meio]

    if candidato == alvo:
      return meio, consultas
    if candidato < alvo:
      esquerda = meio + 1
    else:
      direita = meio - 1

  return -1, consultas


lista_ordenada = [10, 20, 30, 40, 50, 60, 70]
lista_desordenada = [40, 10, 70, 20, 60, 30, 50]
lista_vazia = []

cenarios = [
    ("Alvo presente (30)", lista_desordenada, lista_ordenada, 30),
    ("Alvo ausente (25)", lista_desordenada, lista_ordenada, 25),
    ("Lista vazia (alvo 30)", lista_vazia, lista_vazia, 30),
]

for titulo, l_seq, l_bin, alvo in cenarios:
  idx_seq, cons_seq = busca_sequencial(l_seq, alvo)
  idx_bin, cons_bin = busca_binaria(l_bin, alvo)
  print(f"=== {titulo} ===")
  print(f"  Sequencial -> índice: {idx_seq} | consultas: {cons_seq}")
  print(f"  Binária    -> índice: {idx_bin} | consultas: {cons_bin}")