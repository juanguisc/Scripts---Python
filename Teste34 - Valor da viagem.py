d=int(input('Digite a distancia da viagem: '))
c=d*0.50
a=d*0.45
if d<=200:
    print('O valor da viagem será {:.2f} reais.'.format(c))
else:
    print('O valor da viagem será {:.2f} reais.'.format(a))
