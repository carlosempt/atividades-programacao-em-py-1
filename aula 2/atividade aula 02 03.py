#atividade 3 imc
peso = float(input("Digite seu Peso: "))
altura = float(input("Digite sua Altura: "))
imc = peso / (altura * altura)
if (imc < 18.5):
    print(imc) 
    print("Abaixo do Peso")
else: 
    if ( 18.5 <= imc < 25):
        print("IMC =", imc) 
        print("Peso Normal")
    else:
        if(25 <= imc < 30):
            print(imc)
            print("Sobre Peso")
        else:
            if(30 <= imc < 35):
                print(imc) 
                print("Obesidade Grau 1")
            else:
                if(imc >=35) and (imc <= 39.9):
                    print(imc) 
                    print("Obesidade Grau 2")
                else:
                    print(imc) 
                    print("Obesidade Grau 3 (mórbida)")