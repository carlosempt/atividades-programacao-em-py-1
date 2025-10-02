# Conversor de notas para conceitos
usuario = float(input("Digite uma nota de 0 a 10: "))
if (usuario>=9):
    print("Conceito A")
else:
    if(usuario>=7):
        print("Conceito B")
    else:
        if(usuario>=5):
            print("Conceito C")
        else:
            if(usuario>=3):
                print("Conceito D")
            else:
                print("Conceito E")
