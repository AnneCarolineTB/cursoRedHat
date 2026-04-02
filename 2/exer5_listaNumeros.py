linha = input(" insira vários números em uma única linha ")
numeros = linha.split()

for numero in numeros:
    numero = float(numero)
    if numero > 0:
        print(numero, end=" ")
print()