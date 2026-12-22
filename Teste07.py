n1=int(input('Digite um numero'))
n2=int(input('Digite outro numero'))
s=n1*n2
m=n1-n2
l=n1+n2
p=n1/n2
k=n1**n2
j=n1//n2
i=n1%n2
print('O resultado da multiplicação é {}, da conta de menos é {}, da soma é {}, da divisão é {:.3f},'.format(s,m,l,p), end=' ')
print('da potenciação é {}, da divisão inteira é {}, e resta {}.'.format(k,j,i))   
# Ordem é (), depois **, depois*,/,//,%, conforme eles aparecem e por ultimo + e -.
# Para achar a raiz quadrada faça n1**1/2, a raiz cubica n1**1/3.
print('='*100)
print('O resultado da multiplicação é {},\nda conta de menos é {},\nda soma é {},\nda divisão é {:.3f},'.format(s,m,l,p), end=' ')
print('\nda potenciação é {},\nda divisão inteira é {},\ne resta {}.'.format(k,j,i))
