text = str(input("Digite seu texto: ")).lower()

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

textsepa = text.split()


if "ana" in textsepa:
    print("tem ana")
else:
    print("não tem ana")