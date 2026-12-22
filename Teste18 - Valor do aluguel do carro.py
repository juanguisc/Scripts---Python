n1=float(input('Quantos km o carro percorreu? '))
n2=int(input('Quantos dias o carro foi alugado? '))
n3=60*n2
n4=0.15*n1
print('O preço a pagar é R${:.2f}.'.format(n3+n4))
n5=(60*n2) + (0.15*n1)
print('O preço a pagar é R${:.2f}.'.format(n5))
