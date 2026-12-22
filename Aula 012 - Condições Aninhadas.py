x = str(input('Qual é o seu nome? '))
if x == 'Juan':
    print('Que nome bonito!')
elif x == 'Felipe' or x == 'Alex' or x == 'Mateus':
    print('Que nome normal!')
elif x in 'Ana Julia Claudia':
    print('Seu nome é feminino')
else:
    print('Que nome feio!')
print('Tenha um bom dia,{}!'.format(x))
