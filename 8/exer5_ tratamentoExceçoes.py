import sys

if len(sys.argv) != 3:
    print("Uso: arquivo_de_entrada arquivo_de_saída")
    exit(1)

try:
    fin = open(sys.argv[1], "r")
    fout = open(sys.argv[2], "w")
except IOError as ioe:
    print("Falha ao abrir arquivo: ", ioe)
    exit(2)

while True:
    line = fin.readline()
    if not line:
        break
    fout.write(line)

fin.close()
fout.close()