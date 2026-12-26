numero = int(input('Me diga um número de 1 a 9999: '))
unidade = numero // 1 % 10
dezena = numero // 10 % 10
centena = numero // 100 % 10
milhar = numero // 1000 % 10
print(f'Calculando{numero}')
print(f'UNIDADE: {unidade}')
print(f'DEZENA: {dezena}')
print(f'CENTENA: {centena}')
print(f'MILHAR: {centena}')
