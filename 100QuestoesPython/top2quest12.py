s = int(input("Digite o total de segundos:\n"))

hr = s // 3600
min = (s % 3600) // 60
restos = s % 60

print(f"{hr} Horas\n{min} Minutos\n{restos} Segundos")

