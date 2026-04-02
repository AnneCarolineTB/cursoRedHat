frase = input("Digite uma frase: ")

primeiro = frase[0]
ultimo = frase[-1]

print(f"Primeiro caractere: '{primeiro}' ocorre {frase.count(primeiro)} vezes")
print(f"Último caractere: '{ultimo}' ocorre {frase.count(ultimo)} vezes")
