#Pagina 114, capítulo 3
#Programa recebe a quantidade de km percorridos com um carro alugado e a quantidade de dias. Calcule o preço a pagar
#Custo do carro: R$60/dia + R$0,15$/km

distancia = float(input("Digite a distancia percorrida em quilometros: "))
tempo = int(input("Digite quantos dias o cliente ficou com o carro: "))

preco_distancia = distancia * 0.15
preco_tempo = tempo * 60
preco_total = preco_distancia + preco_tempo

print(f"O preço total a ser pago é de R${preco_tempo:.2f} pelo preíodo de aluguel, e R${preco_distancia:.2f} pela quilometragem")
print(f"Os valores totalizam R${preco_total:.2f}")