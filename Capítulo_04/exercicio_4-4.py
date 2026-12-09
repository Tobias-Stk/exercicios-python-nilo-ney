#Pagina 123, capítulo 4
#Criar um programa que leia o salario via input e calcule o valor do aumento.
#Salarios > R$1250 ganham 10% e os inferiores ganham 15%.

salario = float(input("Informe o salario atual: "))
if salario > 1250:
    aumento = salario * 0.10
    novo_salario = salario + aumento
    print(f"Com o aumento total de R${aumento}, o valor do novo salario será de R${novo_salario}")

if salario <= 1250:
    aumento = salario * 0.15
    novo_salario = salario + aumento
    print(f"Com o aumento total de R${aumento}, o valor do novo salario será de R${novo_salario}")