#calculadora de IMC
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso/(altura*altura)
if (imc < 18.5):
    print("IMC= ",imc)
    print("Abaixo do Peso")
elif (18.5 <= imc < 25):
    print("IMC= ",imc)
    print("Peso Normal")
elif(25<= imc < 30):
    print("IMC= ",imc)
    print("Sobre Peso")
elif(30<= imc < 35):
    print("IMC= ",imc)
    print("Obesidade Grau 1")
elif(35<= imc < 40):
    print("IMC= ",imc)
    print("Obesidade Grau 2")
else:
    print("IMC= ",imc)
    print("Obesidade Grau 3")

