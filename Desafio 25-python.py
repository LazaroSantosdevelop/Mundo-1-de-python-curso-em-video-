nome = input('Me diga o seu nome: ').title()

tem_ou_não = "Silva" in nome
if tem_ou_não == True:
    print('O seu nome tem Silva ')
else:
    print('O seu nome não tem Silva ')
