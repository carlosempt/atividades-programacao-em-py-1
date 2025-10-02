#beneficio
idade = int(input("Digite sua idade: "))
salario = float(input("Digite seu salario: "))
if (idade > 18) and (salario <= 2000):
    print("Possui direito ao beneficio ")
else:
    if idade > 60: 
        print("Possui direito ao beneficio ")
    else: 
        print("Não possui o direito ao beneficio")