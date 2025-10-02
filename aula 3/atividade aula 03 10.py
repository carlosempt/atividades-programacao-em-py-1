#ano bissexto
ano = int(input("Digite um ano: "))
bissexto = ano % 4 
naobis = ano % 100
bissexto2 = ano % 400
if (bissexto < 1) and (naobis >= 1) or (bissexto2 <= 1):
    print("Ano bissexto")
else:
    print("Ano não bissexto")
    

    