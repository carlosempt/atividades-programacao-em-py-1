#Calculadora de tarifas de onibus
idade = int(input("Digite a sua idade: "))
cartao = input("Possui carteira de estudante?(S/N) ")
if (idade < 6) or (idade > 65):
    print("Tarifa de ônibus Grátis")
else:
    if(cartao == "S"):
        print("Você possui desconto de 50%")
    else:
        print("Tarifa Normal")



   
    

    
