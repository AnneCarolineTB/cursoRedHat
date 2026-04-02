from sys import argv
fmt = "{:20} {:^5} {:^5} {:^5}"
print(fmt.format("NOME DO ARQUIVO", "LINHAS", "PALAVRAS", "CARACTERÍSTICAS"))

for filename in argv[1:]:
    f = open(filename, "r")
    lines = words = chars = 0
    for line in f:
        lines += 1
        chars += len(line)
        data = line.split(None)
        words += len(data)
    f.close()
    print(fmt.format(filename, lines, words, chars))