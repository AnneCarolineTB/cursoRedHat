def positive(alist):
    resultado = []
    for element in alist:
        if element > 0:
            resultado.append(element)
    return resultado


data = [5, 10, -10, 20, 30]
resultado = positive(data)
print(resultado)
