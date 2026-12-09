#Pagina 121, capítulo 4
#Criar um programa que leia o input que informa velocidade. Se a velocidade for > 80km/h, printe que houve multa
#Multa = R$5,00 por km acima de 80km/h


velocidade = int(input("Digite a velocidade em km/h: "))

if velocidade > 80:
    multa = (velocidade - 80) * 5
    print(f"Você foi multado em R${multa},00")
    
if velocidade <= 80:
    print("Não houve multa.")