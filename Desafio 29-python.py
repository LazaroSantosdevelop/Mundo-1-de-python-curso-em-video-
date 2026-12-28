velocidade = int(input('A velocidade em que o carro percorria:'))
multa = velocidade * 7
if velocidade > 80:
    print('O carro ultrapassou a velocidade permitida!!!')
    print(f'O dono ira ter que pagar uma multa de R$ {multa},00')
else:
    print('O carro está dentro das normas de trânsito')
