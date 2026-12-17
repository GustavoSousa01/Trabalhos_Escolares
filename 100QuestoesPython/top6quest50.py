

txt = str(input("Digite seu texto: "))

txtinv = txt[::-1]

if txt == txtinv:
    print("é palindromo")
else:
    print("não é palindromo")