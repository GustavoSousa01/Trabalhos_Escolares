vc = float(input("Insira o valor da compra:\nR$"))

if vc <= 0:
    print("valores negativos ou iguais a zero não serão aceitos")


lc = str(input("Insira a região da compra (Local ou Outras):\n")).lower()

if lc == "local":
    if vc >= 150:
        frete = 0
    else:
        frete = 15

elif lc == "outras" or lc == "outra":
    if vc >= 300:
        frete = 0
    else:
        frete = 35

else:
    print("Entrada Inválida")

vf = vc + frete

print(f"Preço final: {vf}\nPreço: {vc}\nFrete: {frete}")