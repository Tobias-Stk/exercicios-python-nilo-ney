#Pagina 113, capítulo 3
#Criar um programa que calcule o tempo de viagem tendo a distancia e a velocidade média


distancia = float(input("Digite a distancia da viagem em quilometros: "))
velocidade_media = float(input("Digite a velocidade média esperada em quilometros por hora: "))

tempo_viagem = distancia / velocidade_media

print(f"O tempo total de viagem de é {tempo_viagem:.2f} horas")