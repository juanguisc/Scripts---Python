from random import choice,shuffle,random
a1='Felipe'
a2='Juan'
a3='Mateus'
a4='Alex'
lista=[a1,a2,a3,a4]
shuffle(lista)
print(lista)

a5=(input('Digite o nome do primeiro aluno: '))
a6=str(input('Digite o nome do segundo aluno: '))
a7=str(input('Digite o nome do terceiro aluno: '))
a8=str(input('Digite o nome do quarto aluno: '))
lista2=[a5,a6,a7,a8]
shuffle(lista2)
print(lista2)
