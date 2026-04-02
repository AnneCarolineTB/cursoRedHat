fmt = "Dentro da Função: {} do módulo {}"


def one():
    print(fmt.format(one.__name__, __name__))


def two():
    print(fmt.format(two.__name__, __name__))
