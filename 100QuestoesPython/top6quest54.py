
text = str(input("Digite seu texto:\n"))

for i in text:
    if i == ".":
        text = text.replace(".", " ")
    if i == ",":
        text = text.replace(",", " ")
    if i == "?":
        text = text.replace("?", " ")
    if i == "!":
        text = text.replace("!", " ")
    if i == ":":
        text = text.replace(":", " ")
    if i == ";":
        text = text.replace(";", " ")
        
textfil = text.split()

palavras = 0
quantcara = 0
maiorpalavra = ""

for palavra in textfil:
    palavras += 1
    
for palavra in textfil:
    for letra in palavra:
        quantcara += 1
        
for palavra in textfil:
    if len(palavra) > len(maiorpalavra):
        maiorpalavra = palavra

tamedpala = quantcara / palavras

print(f"A quantidade de palavras é :{palavras}")
print(f"A quantidade de caracteres é :{quantcara}")
print(f"O tamanho médio de palavra é: {tamedpala}")
print(f"A maior palavra é: {maiorpalavra}")
