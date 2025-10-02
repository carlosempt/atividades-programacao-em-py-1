#atividade 02 notas
nota = float(input("Digite a nota do aluno: "))
if (nota>=90):
    print("Aprovado com Excelência")
else:
    if(nota >= 70):
        print("Aprovado")
    else: 
        if(nota>=50):
            print("Recuperação")
        else:
            print("Reprovado")
            