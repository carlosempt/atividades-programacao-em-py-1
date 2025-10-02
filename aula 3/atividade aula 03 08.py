#classificação de triângulos
lado1 = float(input("Digite o tamanho do lado 1 do triangulo: "))
lado2 = float(input("Digite o tamanho do lado 2 do triangulo: "))
lado3 = float(input("Digite o tamanho do lado 3 do triangulo: "))
equilatero = (lado1 == lado2 == lado3)
escaleno=(lado1 != lado2 != lado3)
if (equilatero):
    print("Triângulo Equilátero")
else:
    if(escaleno):
        print("Triângulo Escaleno")
    else:
        print("Triângulo Isósceles")
