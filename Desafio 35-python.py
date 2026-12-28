reta1 = float(input('Mr diga uma reta do triângulo: '))
reta2 = float(input('Me diga a segunda reta do triângulo: '))
reta3 = float(input('Me diga a ultima reta do triângulo: '))
if reta1 + reta2 > reta3 and reta1 + reta3 > reta2 and reta3 + reta2 > reta1:
    print('Com as suas 3 retas daria para formar um triângulo')
else:
    print('não daria para formar um triângulo com os valores apresentados!!!')
