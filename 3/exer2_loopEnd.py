numbers = []
prompt = "Digite um número (ou a palavra 'fim' para sair) "
while True:
    data = input(prompt)
    if data == "fim":
        break
    numbers.append(int(data))

print("a lista é:", numbers)
total = 0
for value in numbers:
    total += value
print("a soma dos numeros é:", total)