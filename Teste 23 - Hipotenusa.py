op=float(input('Digite o valor do cateto oposto: '))
adj=float(input('Digite o valor do cateto adjacente: '))
#Hipotenusa = raiz quadrada da soma dos quadrados do cateto oposto e do adjacente.
print('A hipotenusa é {}.'.format((op**2+adj**2)**(1/2)))
from math import hypot
print('A hipotenusa é {}.'.format(hypot(op,adj)))
