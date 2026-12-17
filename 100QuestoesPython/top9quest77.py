def resumir(valores):
    maximo = max(valores)
    minimo = min(valores)
    quant = len(valores)
    soma = sum(valores)
    media = soma/quant

    return maximo, minimo, quant, soma, media


val = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(resumir(val))
