
n = int(input("Digite o valor para seu fatorial:\n"))

if n < 0:
    print("O fatorial não está definido para números negativos.")
else:
    r = 1
    for i in range(1, n + 1):
        r *= i
        
    print(r)