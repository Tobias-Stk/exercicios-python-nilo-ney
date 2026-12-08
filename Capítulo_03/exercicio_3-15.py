#Pagina 114, capítulo 3
#Programa redução de vida de fumante, leia a quantidade de cigarros por dia e o período em anos fumando.
#Perde-se 10min de vida a cada cigarro, calcule quantos dias de vida o fumante perderá e apresente o total em dias

cig_dia = int(input("Quantos cigarros você fuma por dia? "))
tempo_fuman = int(input("Há quantos anos que você fuma? "))

minuto_perdido_dia = cig_dia * 10
hora_perdida_dia = minuto_perdido_dia / 60
dias_perdidos_ano = hora_perdida_dia * 365 / 24
dias_perdidos_total = dias_perdidos_ano * tempo_fuman

print(f"Você já perdeu {dias_perdidos_total:.2f} dias de vida")