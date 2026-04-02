mapeamento = {0: 'zero', 1: 'um', 2: 'dois', 3: 'três', 4: 'quatro',
           5: 'cinco', 6: 'seis', 7: 'sete', 8: 'oito', 9: 'nove'}

numero = input("digite um numero: ")

for digit in numero:
    print(mapeamento[int(digit)], end=" ")

print()

mapeamento = {'0': 'zero', '1': 'um', '2': 'dois', '3': 'três', '4': 'quatro',
           '5': 'cinco', '6': 'seis', '7': 'sete', '8': 'oito', '9': 'nove'}

numero = input("digite um numero: ")

for digit in numero:
    print(mapeamento[digit], end=" ")

print()