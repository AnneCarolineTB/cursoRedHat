fname1 = input("Digite o nome do arquivo de entrada: ")
fname2 = input("Digite o nome do arquivo de saída: ")

fin = open(fname1, "r")
fout = open(fname2, "w")

while True:
    line = fin.readline()
    if not line:
        break
    fout.write(line)

fin.close()
fout.close()