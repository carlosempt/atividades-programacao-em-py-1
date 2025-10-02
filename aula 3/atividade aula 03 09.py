#Calculo de bonus salarial
salario = float(input("Digite seu salario: "))
bonus1= salario * (20/100)
bonus2= salario * (10/100)
bonus3= salario * (5/100)
if (salario < 2000):
    print("Recebe bônus de 20%:", bonus1 ) 
else:
    if(salario <= 5000):
        print("Recebe bônus de 10%:", bonus2)
    else:
        print("Recebe bônus de 5%:", bonus3)
        

    
