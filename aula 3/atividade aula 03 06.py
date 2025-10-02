#usuario digita a nota do aluno
nota = float(input("Digite a nota do Aluno: "))
if (nota >= 7): 
    print("Aluno Aprovado")
else:
    if(nota >= 5):
        print("Aluno de Recuperação")
    else:
        print("Aluno Reprovado")
