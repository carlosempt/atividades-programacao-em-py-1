#par e impar
numero = int(input("Digite um numero: "))
resto = numero % 2 
if (resto >= 1):
    print("Este número é ímpar")
else:
    print("Este número é par")