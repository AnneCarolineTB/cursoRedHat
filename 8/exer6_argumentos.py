import sys
import os
import time

if len(sys.argv) != 3:
    print("uso: " + sys.argv[0], "tamanho do nome do diretório")
    exit(1)

files = os.listdir(sys.argv[1])
os.chdir(sys.argv[1])

for file in files:
    data = os.stat(file)
    if data[6] > int(sys.argv[2]):
        print(file, data[6], time.ctime(data[8]))
