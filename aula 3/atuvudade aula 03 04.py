#ingresso por idade
idade = int(input("Digite sua Idade: "))
if ( idade < 12) or ( idade > 60):
    print("O ingresso custa R$ 15.00")
else:
    print("O ingresso custa R$ 30.00")
