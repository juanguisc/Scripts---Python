n=(input('Digite o nome de uma pessoa: '))
b=n.split()
#Quebra o texto em varias palavras começando da palavra 0.
c=b[0]
#Seleciona a palavra 0 que é a primeira.
d=b[-1]
#-1 seria a ultima palavra e -2 a penutlima e assim por diante.
print('O primeiro nome é {}.'.format(c))
print('O ultimo nome é {}.'.format(d))
