#Pagina 113, capítulo 3
#Criar um programa que receba valores de dias, horas, minutos e segundos via input e retorne o tempo total em segundos

dia = int(input("Digite os dias: "))
hora = int(input("Digite as horas: "))
min = int(input("Digite os minutos: "))
seg = int(input("Digite os segundos :"))

convM = min * 60
convH = hora * 60**2
convD = dia * (60**2 * 24)

soma = seg + convM + convH + convD

print(f"O tempo total informado em segundos é {soma}")