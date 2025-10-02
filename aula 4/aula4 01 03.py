'''n = int(input("Digite os numeros para a soma: "))
while n != 0 :
    n = n + n
    n = int(input("Digite os numeros para a soma: "))
    n3 = n + n 
    if n == 0 :
        print(n3)'''

soma = 0

while True:
    numero = int(input("Digite um número (0 para sair): "))
    if numero == 0:
        break
    soma += numero

print(f"A soma dos números digitados é: {soma}")