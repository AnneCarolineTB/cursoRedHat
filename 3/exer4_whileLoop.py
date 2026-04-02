palavras = set()

prompt = "Digite Palavras (ou digite 'fim' para sair) "
while True:
    data = input(prompt)
    if data == "fim":
        break
    palavras.update(data.split())

the_list = sorted(palavras)

for palavra in the_list:
    print(palavra)

print(len(the_list), "palavras em tudo")