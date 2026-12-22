a=float(input('Digite o primeiro numero: '))
b=float(input('Digite o segundo numero: '))
c=float(input('Digite o terceiro numero: '))

maior=a
if b>a and b>=c:
    maior=b 
if c>a and c>b:
    maior=c
print('O maior numero é {}.'.format(maior))

menor=a
if b<a and b<=c:
    menor=b
if c<a and c<b:
    menor=c
print('O menor numero é {}.'.format(menor))

#Embora funcione há um erro de lógica por parte do professor eo meu esta mais
#correto pois neste caso se b e c forem iguais o maior vai ser automaticamen
#te o a mesmo que ele seja menor.

#Consertei adicionando b>=c no maior e b<=c no menor.
