#Pagina 130, capítulo 4
#criar um programa para calcular a conta do fornecimento de energia
#é um enunciado um pouco extenso que também possui uma tabela, favor conferir no livro para revisão

energia = float(input("Informe quantos kWh foram consumidas: "))
tipo = input("Informe qual o seu tipo de instalação:\n R para residencias\n I para industrias\n C para comercios\n")

if tipo == "R":
    if energia <= 500:
        preco = energia * 0.40
    else:
        preco = energia * 0.65

elif tipo == "C":
    if energia <= 1000:
        preco = energia * 0.55
    else:
        preco = energia * 0.60

elif tipo == "I":
    if energia <= 5000:
        preco = energia * 0.55
    else:
        preco = energia * 0.60

else:
    print("Invalido!\nSelecione apenas as opções fornecidas!")

print(f"O valor da sua conta de luz será de R${preco:.2f}")