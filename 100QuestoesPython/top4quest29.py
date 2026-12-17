'''
x = 1

while x <= 5:
    print(x)


O problema ocorre pois x nunca vai ser maior doque cinco, x sempre vai ser 1, portanto o loop irá ser infinito e o prinx(x) também
O correto é:
'''

x = 1

while x <= 5:
    print(x)
    x += 1
