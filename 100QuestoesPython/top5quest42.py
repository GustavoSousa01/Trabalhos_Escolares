

n = int(input("Adicione o número para descobrir se é primo:\n"))

if n < 2 and n > 0:
    print("Não é primo")

else:
    primo = True

    for i in range(2, n):

        if n % i == 0:
            primo = False
            break

if primo:
    print("é primo")
else:
    print("não é primo")
            
            

        

