d = float(input('Digite o dia do seu nascimento '))
m = float(input('Digite o mês do seu nascimento '))
a = float(input('Digite o ano do seu nascimento '))

a1 = 2026-a
m1 = 12-m
d1 = 9-d

a2 = a1*365
m2 = m1*30
r = (d1+m2+a2)/365

if r >= 18 and r < 19:
    print('Sua idade é {}, esta na hora de se alistar'.format(r))
elif r < 18:
    print('Sua idade é {}, ainda não esta na hora de se alistar'.format(r))
else:
    print('Sua idade é {}, passou da hora de se alistar'.format(r))    

