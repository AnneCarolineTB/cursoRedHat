def get_values():
    x = int(input("Digite um numero: "))
    y = int(input("Digite outro numero: "))
    return (x, y)


def soma():
    x, y = get_values()
    print(f"{x}+{y}={x+y}\n")


def subtração():
    x, y = get_values()
    print(f"{x}-{y}={x-y}\n")


def multiplicação():
    x, y = get_values()
    print(f"{x}*{y}={x*y}\n")


def divisão():
    x, y = get_values()
    print(f"{x}/{y}={x/y:.2f}\n")


def sair():
    print("Saindo...")
    exit()


def not_an_option():
    print("Esta calculadora não consegue fazer isso...\n")


calc = {"1": soma, "2": subtração, "3": multiplicação, "4": divisão, "5": sair}
while True:
    print("Opções de calculadora:")
    for key in calc:
        print(f"{key}. {calc[key].__name__.capitalize()}")
    choice = input("Escolha uma ação: ")

    calc.get(choice, not_an_option)()
