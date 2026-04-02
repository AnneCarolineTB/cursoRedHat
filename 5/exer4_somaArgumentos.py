from sys import argv

total = 0
valores = argv[1:]

for item in valores:
    total += float(item)

print("Total:", total)

if len(valores) > 0:
    print("Média:", total / len(valores))
else:
    print("Média: não é possível (sem valores)")