numero1 = int(input("Digite um numero: "))
numero2 = int(input("Digite outro numero: "))

if numero1 > numero2:
    numero1, numero2 = numero2, numero1  

inicio = numero1
total = 0
while(inicio <= numero2):
    total += inicio
    inicio += 1

print("Total = ", total)