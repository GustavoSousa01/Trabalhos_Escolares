senha = "python123"
tentativas = 3

chute = str(input("Digite a senha:\n"))

while tentativas > 1:
    if chute == senha:
        print("Você Acertou!!!")
        break
    
    else:
        tentativas -= 1
        chute = str(input("Digite a senha:\n"))
        
        if tentativas == 1:
            print("Você Perdeu!!!")
        

        