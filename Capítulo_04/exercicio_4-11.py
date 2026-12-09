#Pagina 130, capítulo 4
#criar um programa pra aprovação de emprestimo para compra de uma casa. Deve ler o valor da casa, o salario, e a quantidade de anos pra pagar
#o valor da prestação não pode superar 30% do salario ao mês
#o valor da prestação será o valor da casa dividido pelo número de meses a pagar


salario = float(input("Digite o salario: "))
preco = float(input("Informe o valor do imovel: "))
tempo_ano = int(input("Informe por quantos anos você quer financiar a casa: "))
tempo_mes = tempo_ano * 12
percentual_salario = salario * 0.3
preco_prestacao = preco / tempo_mes

if preco_prestacao <= percentual_salario:
    print(f"Com esses valores, você será capaz de quitar os R${preco} do imovel em {tempo_ano} anos, pagando uma mensalidade de R${preco_prestacao:.2f}")
else:
    print("Você não será capaz de realizar esse financiamento, aumente o número de anos para a quitação ou busque um imovel de menor valor")