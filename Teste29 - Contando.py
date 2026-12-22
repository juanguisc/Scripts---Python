n=(input('Digite uma frase: '))
b=n.lower()
print(b.count('a'))
#Conta quantas vezes tem o 'a'
print(b.find('a'))
#Ele acha a posição em que a aparece a, se for a primeira conta como 0.
print(b.find('a')+1)
#finda encontra a primeira vez que aparece alguma letra ou mais de uma junta.
#Colocando o '+1', faz com que comece a contar do 1, entao a primeira
#letra vai estar na posição 1.
print(b.rfind('a')+1)
#Com rfind ele começa a contar da direita pra esquerda
#letra vai estar na posição 1.
