num = input("Digite um numero: ")

if not num.isnumeric():
    print("o numero que vc digitou nao é inteiro")
else:
    print("o numero que vc digitou", num, "tem", len(num), "digitos")
