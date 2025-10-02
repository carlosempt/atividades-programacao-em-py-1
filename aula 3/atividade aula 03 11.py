#jogo de adivinhação
numerosecreto = 2005
usuario = int(input("Digite o numero secreto: "))
if (usuario > numerosecreto):
    print("Muito alto!")
else:
    if (usuario < numerosecreto):
        print("Muito baixo!")
    else:
        print("Parabéns!")

