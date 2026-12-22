vc = float(input('Qual o valor da casa? '))
s = float(input('Qual o seu salário? '))
a = int(input('Em quantos anos você irá pagar? '))
m = vc/(a*12)
p = s/100*30

if m <= p:
    print('A prestação mensal é de {}, que é menor que 30% do salário, portanto o empréstimo foi aceito.'.format(m))
else:
    print('A prestação mensal é de {}, que é maior que 30% do salário, portanto o empréstimo foi negado.'.format(m))
