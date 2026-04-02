def positive(*numeros, num=0):
    resultado = 0
    for element in numeros:
        if element > num:
            resultado += 1
    return resultado


limit = 20
res = positive(5, -10, 80, 20, 30, num=limit)
print(f"Existe/Existem valores {res} maiores que {limit}")