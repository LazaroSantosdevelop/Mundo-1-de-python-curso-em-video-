nome = input('Me diga o seu nome: ').upper().split()

tem_ou_não = "SANTO" in nome[0]
if tem_ou_não == True:
    print('O seu nome começa com Santo ')
else:
    print('O seu nome não começa com Santo')
