#Pagina 123, capítulo 4
#Criar um programa que leia 3 números e printe o maior e o menor

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))
n3 = float(input("Digite o terceiro número: "))

#Aqui serão checados os maiores
if n1 > n2 and n1 > n3:
    print(f"O primeiro número ({n1}) é o maior entre os 3 números)")
if n2 > n1 and n2 > n3:
    print(f"O segundo número ({n2}) é o maior entre os 3 números)")
if n3 > n1 and n3 > n2:
    print(f"O terceiro número ({n3}) é o maior entre os 3 números)")

#Aqui serão checados os menores
if n1 < n2 and n1 < n3:
    print(f"O primeiro número ({n1}) é o menor entre os 3 números)")
if n2 < n1 and n2 < n3:
    print(f"O segundo número ({n2}) é o menor entre os 3 números)")
if n3 < n1 and n3 < n2:
    print(f"O terceiro número ({n3}) é o menor entre os 3 números)")