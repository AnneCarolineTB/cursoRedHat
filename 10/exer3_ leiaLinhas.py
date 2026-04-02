import re

while True:
    line = input("Digite uma linha: NNAA ... DESC: ")
    ans = re.search(r"^(\d\d)([A-Z][A-Z])\s+(.*)$", line)
    if ans:
        print("O NÚMERO É", ans.group(1))
        print("ALFA É", ans.group(2))
        print("DESCRIÇÃO É", ans.group(3))
    else:
        print(line, "NÃO CORRESPONDE A NNAA ... DESC")
