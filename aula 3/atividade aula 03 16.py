#calculadora de imposto de renda
salario = float(input("Digite seu salario bruto: "))
if (salario < 1900):
    print(salario)
elif (1900 <= salario < 2800):
    print(salario - (salario * (7.5/100)))
elif(2800 <= salario < 3700):
    print(salario -(salario * (15/100)))
elif(3700 <= salario < 4600):
    print(salario - (salario * (22.5/100)))
else:
    print(salario - (salario * (27.5/100)))
