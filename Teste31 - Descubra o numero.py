from random import random, randint
from time import sleep#outro modulo
x=randint(1,5)
z=int(input('Digite um numero de 1 a 5: '))
print('Processando...')
sleep(2)#Faz o programa esperar um pouco pra responder. Nesse caso é 2
#segundos mas pode mudar o valor.
if z==x:
    print('Voce acertou')
else:
    print('Voce errou')
