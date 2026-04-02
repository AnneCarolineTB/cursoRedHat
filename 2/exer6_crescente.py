n1 = int(input("Digite um numero com um limite inferior: "))
n2 = int(input("Digite um numero com um limite superior: "))
incremento = int(input("digite um intervalo: "))

for i in range(n1, n2 + 1, incremento):
    print(i)