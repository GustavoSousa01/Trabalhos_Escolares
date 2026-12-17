def eh_primo(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

primosint = []

na = int(input("Digite o valor para descobrir se é primo: "))

for i in range(1, na):
    if eh_primo(i):
        primosint.append(i)



print(f"Existem {len(primosint)} no intervalo de 1 até {na}")