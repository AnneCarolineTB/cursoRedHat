numero1 = int(input("Digite um numero: "))
numero2 = int(input("Digite outro numero: "))

inicio = numero1
total = 0
while(inicio <= numero2):
    total += inicio
    inicio += 1

print("Total = ", total)