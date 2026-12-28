distância = int(input('Me diga a distância percorrida em km:'))
if distância <= 200:
    print(f'O preço a ser pago é de {distância / 2:.2f}')
else:
    print(
        f'o preço a ser pago por essa longa viagem é de: {distância * 0.45:.2f}')
