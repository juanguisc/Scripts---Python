num=float(input('Digite um número: '))
#Desta forma ele arredonda pro maior
print('A parte inteira do número é {:.0f}'.format(num))
#Da pra fazer sem o math desse jeito
print('A parte inteira do número é {:.0f}'.format(int(num)))
#Desta forma ele elimina os número adjacentes sem arredondar(Forma correta desse exercico)
from math import trunc
print('A parte inteira do número é {}'.format(trunc(num)))
