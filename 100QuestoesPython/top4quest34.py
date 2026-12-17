
pv = 0
pa = 0
pr = 0
ppa = 0


while True:
    pn = int(input("Digite o valor do peso númerico:\n"))

    while pn < -1 or pn == 0:
        print("Valores não aceitos")

    if pn > 0 and pn < 150:
        pv += 1

    if pn>= 150 and pn <= 220:
        ppa += pn
        pa += 1

    if pn> 220:
        pr += 1

    if pn == -1:
        break

per = pr / pv

per *= 100

mpa = ppa / pa


print(f"Peças Válidas: {pv}\nPeças Aceitas: {pa}\nPeças Recusadas: {pr}\nPercentual de Rejeição: {per}%\nMedia das aprovadas: {mpa}")

