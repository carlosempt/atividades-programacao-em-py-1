#classificação de temperaturas
temp = int(input("Digite a temperatura em Celsius: "))
frio = (temp <= 15)
agradavel = (temp >= 16)
quente = (temp > 25)
if (frio): 
    print(temp,"°C", "Temperatura Fria")
else:
    if (agradavel):
        print(temp,"°C", "Temperatura Agradável")
    elif(quente):
        print(temp,"°C", "Temperatura Quente")



