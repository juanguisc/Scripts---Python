num=float(input('Digite o valor do ângulo: '))
from math import sin,cos,tan,radians
seno=sin(radians(num))
print('O seno é {}'.format(seno))
cosseno=cos(radians(num))
print('O cosseno é {}'.format(cosseno))
tangente=tan(radians(num))
print('A tangente é {}'.format(tangente))
