#Pagina 130, capítulo 4
#Criar uma calculadora que receba 2 números e realize as 4 operações basicas usando os sinais +, -, * e /, e printe o resultado


n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

operacao = input("Qual operação você deseja fazer?\n + para soma\n - para subtração\n * para multiplicação\n / para divisão\n")

if operacao == "+":
    resultado = n1 + n2
    print(f"O resultado é {resultado}")

elif operacao == "-":
    resultado = n1 - n2
    print(f"O resultado é {resultado}")

elif operacao == "*":
    resultado = n1 * n2
    print(f"O resultado é {resultado}")

elif operacao == "/":
    resultado = n1 / n2
    print(f"O resultado é {resultado}")

else:
    print("Opção invalida!")