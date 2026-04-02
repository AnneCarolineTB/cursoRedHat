import sys

hash = {}

for filename in sys.argv[1:]:
    f1 = open(filename, "r")
    for line in f1:
        line = line.strip()
        if line in hash:
            hash[line] += 1
        else:
            hash[line] = 1

names = list(hash.keys())
names.sort()

for name in names:
    print(f"{name:10}{hash[name]:4}")