#Pagina 126, capítulo 4
#Reescrever o Programa 4.4, incluso no livro nas paginas 123 e 124, utilizando else

plano = input("Qual o seu plano de celular? ")
if plano == "falopouco":
    minutos_no_plano = 100
    extra = 0.20
    preco = 50

else:
    if plano == "falomuito":
        minutos_no_plano = 500
        extra = 0.10
        preco = 99

    else:
        print("Não conheço esse plano")

if plano == "falopouco" or plano == "falomuito":
    minutos_consumidos = int(input("Quantos minutos você consumiu? "))
    print("Você vai pagar:")
    print(f"Preço do plano R${preco:10.2f}")
    suplemento = 0
    if minutos_consumidos > minutos_no_plano:
        suplemento = extra * (minutos_consumidos - minutos_no_plano)
    print(f"Suplemento      R${suplemento:10.2f}")
    print(f"Total           R${preco + suplemento:10.2f}")