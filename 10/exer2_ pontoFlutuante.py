
import re

while True:
    line = input("Insira um número de ponto flutuante: ")
    ans = re.search(r"^[+-]?\d+\.\d+$", line)
    if ans:
        print(line, "é um número de ponto flutuante")
        if line[0] == '-':
            print("e é negativo")
        else:
            print("e é positivo")
    else:
        print(line, "NÃO é um número de ponto flutuante")
