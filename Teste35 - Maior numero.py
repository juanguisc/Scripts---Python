a=float(input('Digite o primeiro numero: '))
b=float(input('Digite o segundo numero: '))
c=float(input('Digite o terceiro numero: '))

if a>=b and a>=c:
    print('O maior numero é {}.'.format(a))
if b>a and b>=c:
    print('O maior numero é {}.'.format(b))
if c>a and c>b:
    print('O maior numero é {}.'.format(c))
if a<=b and a<=c:
    print('O menor numero é {}.'.format(a))
if b<a and b<=c:
    print('O menor numero é {}.'.format(b))
if c<a and c<b:
    print('O menor numero é {}.'.format(c))

