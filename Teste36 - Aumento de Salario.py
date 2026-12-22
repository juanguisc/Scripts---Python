s=float(input('Digite o valor do salario '))
a=s*10/100
b=s*15/100
if s>1250:
    print('O aumento sera de {:.2f} reais'.format(a))
else:
    print('O aumento sera de {:.2f} reais'.format(b))
