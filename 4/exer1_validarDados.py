def validate_input():
    value = input("Digite um número inteiro positivo: ")
    if value.isnumeric():
        return int(value)
    else:
        return 0


result = validate_input()
if not result:
    print("Entrada inválida fornecida.")