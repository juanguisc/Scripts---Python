n=(input('Digite um numero de 0 a 9999: '))
e=int(n)
f=e//1000%100
g=e//100%100
h=e//10%100
i=e//1%100
print('Milhar: {} \nCentena: {} \nDezena: {} \nUnidade: {}'.format(f,g,h,i))
#Outra forma de fazer, fica mais correto porque nao da erro se o numero for menos que 4 digitos.
#Desta forma ele ira pegar um numero como '4587' e dividir por 1000 que fica '4,587' e como é '//' ele ira descartar o
#587 e ficar só com o 4. Com o '%'10 ele ira dividir de novo só que por 10 que ira ficar 0,4 e pegar o resto que é 4.
#Quando for por 100 ficara '45,87' sobrará 45 entao ira dividir por 10 que dara 4,5 sobrando 5.
#Quando for por 10 ficara 458,7 sobrando 458 e dividindo por 10 ficara 45,8 restando 8.
#Quando for por 1 ficara 4587 sobrando 4587 e dividindo por 10 ficara 458,7 restando 7.
#Se for um numero com 3 digitos como '587' ele ira dividir por 1000 que ira ficar 0,587 e sobrará '0' dando zero de resultado.
print('_'*20)
a=n[0]
b=n[1]
c=n[2]
d=n[3]
print('Milhar: {} \nCentena: {} \nDezena: {} \nUnidade: {}'.format(a,b,c,d))
