a=input('Digite seu nome completo: ')
print('Seu nome em maiusculo é {}.'.format(a.upper()))
#Deixa o 'a' em maiuscula.
print('Seu nome em minuculo é {}.'.format(a.lower()))
#Deixa o 'a' em minuscula.
x=a.split()
#Quebra o 'a' em palavras separadas.
z=''.join(x)
#Junta o 'a' novamente porem como entre '' não possui o espaço, junta sem espaço.
print('Seu nome tem {} letras.'.format(len(z)))
#Conta quantas casas tem o 'a' junto que virou 'z'.
b=x[0]
#Pega o 'a' separado que é 'x' e seleciona só a primeira palavra que é [0] sendo que a segunda é [1].
print('Seu primeiro nome tem {} letras.'.format(len(b)))
#Conta quantas casas tem a primeira palavra de 'a' que é 'b'.
print('Seu nome tem {} letras.'.format(len(a)-a.count(' ')))
#Outra forma de fazer, ele conta sem os espaços
print('Seu primeiro nome tem {} letras.'.format(a.find(' ')))
#Também funciona mas ele acha o primeiro espaço ou seja se digitarem espaço antes ele conta errado.
