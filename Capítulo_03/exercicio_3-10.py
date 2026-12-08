#Pagina 113, capítulo 3
#Criar um programa pra calcular aumento de salario. Solicita o valor do salario e o percentual de aumento, exibindo então o valor do aumento e o do novo salario.

salario = float(input("Digite o salario atual: R$"))
aumento = float(input("Insira o percentual do aumento: "))

percentual = aumento / 100
aumento_real =  salario * percentual
novo_salario = salario + aumento_real

print(f"O salario aumentara em R${aumento_real}")
print(f"O novo salario será de R${novo_salario}")