#Pagina 113, capítulo 3
#Criar um programa que converta os °C inseridos por input em °F
#Formula: F = (9 x C) / 5 + 32

celsius = float(input("Digite a temperatura em °C para realizar a conversão: "))
fahrenheit = (9 * celsius) / 5 + 32

print(f"{celsius}°C são {fahrenheit}°F")