count = 0
numbers = set()
prompt = "Digite um numero (ou digite 'fim' para sair) "
while True:
    data = input(prompt)
    if data == "fim":
        break

    if data not in numbers:
        numbers.add(data)
    else:
        count += 1

print("O conjunto é:", numbers)
print(count, "valores não são únicos.")