nome = input('Me diga o seu nome:').strip()
maiusculo = nome.upper()
minusculo = nome.lower()
primeiro_nome = nome.split()
espaços = nome.count(' ')
letras_total = len(nome) - espaços
print(f'O seu nome em maisculo é {maiusculo}')
print(f'O seu nome em minusculo é {minusculo}')
print(
    f'O seu primeiro nome é {primeiro_nome[0]} tem ao todo {len(primeiro_nome[0])} letras')
print(f'O seu nome tem ao todo {letras_total} letras')
