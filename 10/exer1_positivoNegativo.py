import re

while True:
    line = input("insira um número inteiro: ")
    ans = re.search(r"^[+-]?\d+$", line)
    if ans:
        print(line, " são todos dígitos")
        if line[0] == '-':
            print("e é negativo")
        else:
            print("e é positivo")
    else:
        print(line, "NÃO são todos dígitos")
