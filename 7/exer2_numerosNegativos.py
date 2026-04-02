def main():
    array = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    while True:
        try:
            result = get_a_number()
        except ValueError:
            print("O resultado não é um número inteiro.")
            continue
        except IndexError as ie:
            print(ie)
            continue

        if result is None:
            break    

        try:
            print(array[result])
        except IndexError:
            print("índice fora do intervalo")


def get_a_number():
    result = input("Digite um número ou 'fim' para encerrar o programa: ")
    if result == "fim":
        return None
    number = int(result)
    if number < 0:
        raise IndexError(f"Índices negativos não são permitidos: {number}")
    return int(result)


if __name__ == "__main__":
    main()
