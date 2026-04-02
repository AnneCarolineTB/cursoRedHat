import random

numero = random.randint(1, 100)

validos = 0
invalidos = 0

print("Estou pensando em um número de 1 a 100.")

while True:
    palpite = input("Tente adivinhar meu número: ")

    if not palpite.isdigit():
        print(f"{palpite} não é um palpite válido.")
        invalidos += 1
        continue

    palpite = int(palpite)

    if palpite < 1 or palpite > 100:
        print(f"{palpite} não é um palpite válido.")
        invalidos += 1
        continue

    validos += 1

    if palpite < numero:
        print(f"{palpite} é muito baixo - tente novamente.")
    elif palpite > numero:
        print(f"{palpite} é muito alto - tente novamente.")
    else:
        if validos == 1:
            print("Você adivinhou meu número na primeira tentativa!")
        else:
            print(f"{palpite} está correto!")
            print(f"Você acertou em {validos} tentativas e errou {invalidos}.")
        break