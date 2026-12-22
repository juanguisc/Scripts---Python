a=input('Digite seu nome completo: ')
print(a.upper())
#Deixa o 'a' em maiuscula.
print(a.lower())
#Deixa o 'a' em minuscula.
x=a.split()
#Quebra o 'a' em palavras separadas.
z=''.join(x)
#Junta o 'a' novamente porem como entre '' não possui o espaço, junta sem espaço.
print(len(z))
#Conta quantas casas tem o 'a' junto que virou 'z'.
b=x[0]
#Pega o 'a' separado que é 'x' e seleciona só a primeira palavra que é [0] sendo que a segunda é [1].
print(len(b))
#Conta quantas casas tem a primeira palavra de 'a' que é 'b'.
