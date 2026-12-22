#Um triângulo só pode ser formado se a soma de 2 lados for menor que a do
#terceiro se qualquer lado for maior não forma
a=int(input('Digite o valor do primeiro lado do triangulo: '))
b=int(input('Digite o valor do segundo lado do triangulo: '))
c=int(input('Digite o valor do terceiro lado do triangulo: '))
if a<b+c and b<a+c and c<a+b:
    print('Formou um triangulo')
else:
    print('Isso não é um triangulo')
