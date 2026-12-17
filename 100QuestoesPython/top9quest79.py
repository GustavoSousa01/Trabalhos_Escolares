def soma_digitos(n):
    if n < 10:
        return n
    return (n % 10) + soma_digitos(n // 10)



numero = int(input("Digite um número inteiro não negativo: "))

if numero < 0:
    print("Entrada inválida: o número não pode ser negativo.")
else:
    print(f"Soma dos dígitos de {numero}: {soma_digitos(numero)}")

print("Teste com 0:", soma_digitos(0))
print("Teste com 204:", soma_digitos(204))