a=input('Digite o nome de uma cidade: ')
b=a.split()
c=b[0]
d=c.lower()
print('santo' in d)

print('_'*20)
cid=str(input('Em que cidade você nasceu? ')).strip()
#strip tira os espaços no começo e final do texto ex: "   São José ".
print(cid[:5].lower() == 'santo')
#O primeiro conta como 0 mas nao conta o ultimo numero entao tem que ser 5.
#Ve se o 0 até 5 é igual a 'santo'. == é igual e = é recebe
