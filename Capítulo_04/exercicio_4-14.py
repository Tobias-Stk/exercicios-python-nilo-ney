#Pagina 131, capítulo 4
#Reescrever o programa proposto no livro utilizando if-elif-else


a = int(input("digite um número: "))

if a < 10:
    print("a é menor que 10")
elif a >= 10 and a < 20:
    print("a é maior ou igual a 10 e menor que 20")
else:
    print("a é maior que 20")