from time import sleep
from random import randint
print('pensando...')
sleep(3)
numero = randint(0, 5)
print('terminei de pensar!')
numero_escolhido = int(input('Me diga um numero de 0 a 5:'))
if numero_escolhido == numero:
    print('Parabéns!!!')
    print(f'Você acertou, era realmente o número {numero}')
else:
    print('Você errou!!!')
    print(f'O numero escolhido era {numero}')
