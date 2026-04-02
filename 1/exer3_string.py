texto = input("Digite um texto: ")

print("Termina com ponto final?", texto.endswith("."))
print("Contém apenas letras?", texto.isalpha())
print("Existe 'x' na sequência?", 'x' in texto)

nova_string = texto.replace("e", "E")
print("String modificada:", nova_string)