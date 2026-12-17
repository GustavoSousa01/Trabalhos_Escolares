
texto = "aaabbc"

if not texto:
    resultado = ""

elif not texto.isalpha():
    resultado = "Erro: Apenas letras de A a Z são permitidas."
    
else:
    res_list = []
    i = 0
    n = len(texto)
    
    while i < n:
        char_atual = texto[i]
        contador = 0
        
        while i < n and texto[i] == char_atual:
            contador += 1
            i += 1
            
        res_list.append(f"{char_atual}{contador}")
        
    texto_codificado = "".join(res_list)
    
    if len(texto_codificado) < len(texto):
        resultado = texto_codificado
    else:
        resultado = texto

print(resultado)