def insertion_sort_com_passos(lista):
 
  copia = list(lista)
  etapas = []

  for i in range(1, len(copia)):
    chave = copia[i]
    j = i - 1

    while j >= 0 and copia[j] > chave:
      copia[j + 1] = copia[j]
      j -= 1

    copia[j + 1] = chave
    etapas.append(list(copia))

  return copia, etapas


original = [7, 3, 5, 2]
ordenada, passos = insertion_sort_com_passos(original)

print(f"Lista original: {original}")
for num_etapa, estado in enumerate(passos, start=1):
  print(f"Fim da etapa {num_etapa}: {estado}")
print(f"Resultado final: {ordenada}")