#Pagina 126, capítulo 4
#criar um programa que leia a distancia em km, calcule o preço da passagem
#viagens até 200km = R$0,50 por km e R$0,45 para mais longas

distancia = int(input("Digite quantos quilometros você quer percorrer: "))

if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45

print(f"O preço da sua passagem é de R${preco:.2f}.")