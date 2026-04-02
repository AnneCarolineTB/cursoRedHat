total = 0
while True:
    try:
        line = input("> ")
        total = total + int(line)
        print("adicionado: " + line)
    except EOFError:
        print("parou")
        break
    except ValueError:
        print("Deve inserir um número")
        continue
    except KeyboardInterrupt:
        print("Use Ctrl-Z (Windows) para terminar")

print("A SOMA É", total)