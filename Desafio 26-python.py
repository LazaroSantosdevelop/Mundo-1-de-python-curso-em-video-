nome = input('Qual o seu nome: ').lower()
apareceu_vezes = nome.count('a')
primeira_vez = nome.find('a')
ultima_vez = nome.rfind('a')
print(f'Ela apraceu ao todo o algarismo (a) {apareceu_vezes} vezes')
print(
    f'A primeira vez que a letra (a) apareceu foi na posição{primeira_vez + 1}')
print(f'A ultima vez que ele apareceu foi na {ultima_vez + 1} ')
