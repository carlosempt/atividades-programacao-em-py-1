#comparação de dois numeros
numero1 = float(input("Digite o numero um: "))
numero2 = float(input("Digite o numero dois: "))
if ( numero1 > numero2):
    print("O numero ",numero1," é maior que o numero ", numero2)
else:
    if(numero2 > numero1): 
        print("O numero ",numero2," é maior que o numero ", numero1)
    else:
        print("O numero ",numero2," é igual ao numero ", numero1)
    