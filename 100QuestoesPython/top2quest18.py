import math

compsal = int(input("Digite o comprimento da sala: "))
largsal = int(input("Digite a largura da sala: "))
ladplac = int(input("Digite o lado de uma placa: "))

arsal = compsal * largsal

quantplac = arsal / ladplac**2

quantplacreserv = arsal / ladplac**2 - (0.1 * (arsal / ladplac**2))

print(f"Área da Sala: {arsal}\nQuantidade de placas: {quantplac}\nQuantidade de placas com reserva de 10%: {quantplacreserv}")