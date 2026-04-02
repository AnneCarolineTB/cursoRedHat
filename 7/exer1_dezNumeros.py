def main():
    array = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    while True:
        try:
            resultado = get_a_number()
        except ValueError:
            print("O resultado não é um número inteiro.")
            continue

        if resultado is None:
            break    

        try:
            print(array[resultado])
        except IndexError:
            print("índice fora do intervalo")


def get_a_number():
    resultado = input("Digite um número ou 'fim' para encerrar o programa: ")
    if resultado == "fim":
        return None
    return int(resultado)


if __name__ == "__main__":
    main()
