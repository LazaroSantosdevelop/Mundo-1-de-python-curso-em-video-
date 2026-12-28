salário = float(input('Digite o salário do funcionário:'))
if salário <= 1250.00:
    print | (
        f'O novo salário do funcionario,após o aumento será de {salário + (salário / 10)}')
elif salário > 1250:
    print(
        f'O novo salário do funcionario,após o aumento será de {salário + (salário * 0.15)} ')
else:
    print('Como diabos você fez isso?')
