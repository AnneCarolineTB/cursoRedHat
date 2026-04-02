palavras = {}

prompt = "digite um pouco de texto (ou digite 'fim' para sair) "
while True:
    data = input(prompt)
    if data == "fim":
        break

    palavra_list = data.split()
    for palavra in palavra_list:
        palavras[palavra] = palavras.get(palavra, 0) + 1

key_list = list(palavras.keys())

print()
print("Palavras e contagem classificadas por Palavras (a chave)")
key_list.sort()
for palavra in key_list:
    print(palavra, palavras[palavra])

print("Palavras e contagem de palavras ordenadas por contagem de palavras (o valor)")

key_list.sort(key=palavras.get)
for palavra in key_list:
    print(palavra, palavras[palavra])
