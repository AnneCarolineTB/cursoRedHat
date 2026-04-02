from sys import argv
fmt = "{:20} {:^5} {:^5} {:^5}"
if len(argv) == 1:
    print("É necessário pelo menos um argumento de arquivo.")
    exit(1)

total = False
argv.pop(0)
if argv[0].startswith("-t"):
    total = True
    argv.pop(0)

tlines = twords = tchars = 0
print(fmt.format("NOME DO ARQUIVO", "LINHAS", "PALAVRAS", "CARACTERÍSTICAS"))

for filename in argv:
    f = open(filename, "r")
    lines = words = chars = 0
    for line in f:
        lines += 1
        chars += len(line)
        data = line.split(None)
        words += len(data)
    f.close()
    print(fmt.format(filename, lines, words, chars))
    twords = twords + words
    tchars = tchars + chars
    tlines = tlines + lines

if total:
    print("=" * 30)
    print(fmt.format("TOTALS", tlines, twords, tchars))