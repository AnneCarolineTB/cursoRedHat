def get_max_length(data):
    return len(max(data, key=len))


palavras = ["ola", "Anne caroline", "a", "ufc", "redhat"]
longest = get_max_length(palavras)

for palavra in palavras:
    print(f"{palavra:>{longest}s}")