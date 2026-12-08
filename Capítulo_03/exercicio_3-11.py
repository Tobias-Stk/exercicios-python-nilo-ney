#Pagina 113, capítulo 3
#Criar um programa que receba o valor de um produto e o percentual de desconto. Printar o valor do desconto e o preço com desconto


preco_inicial = float(input("Digite o preço original da mercadoria: "))
desconto = float(input("Digite o percentual de desconto: "))

desconto_percentual = desconto / 100
desconto_real = desconto_percentual * preco_inicial
preco_final = preco_inicial - desconto_real

print(f"O desconto foi de R${desconto_real}")
print(f"O preço com o desconto é de R${preco_final}")