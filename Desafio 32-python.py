ano = int(input('Digite um ano, para identificar se é bissexto ou não:'))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('O ano que você digitou é bissexto')
else:
    print('O ano não é bissexto')
