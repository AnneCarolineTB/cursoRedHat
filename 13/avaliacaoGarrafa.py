for i in range(99, 0, -1):
    if i > 2:
        print(f"{i} garrafas de água na parede!")
        print(f"{i} garrafas de água!")
        print("Derrube uma")
        print("E passe adiante.")
        print(f"{i-1} garrafas de água na parede!\n")

    elif i == 2:
        print("Duas garrafas de água na parede!")
        print("2 garrafas de água!")
        print("Derrube uma")
        print("E passe adiante.")
        print("Uma garrafa de água na parede!\n")

    elif i == 1:
        print("Uma garrafa de água na parede!")
        print("1 garrafa de água!")
        print("Derrube uma")
        print("E passe adiante.")
        print("Chega de garrafas de água na parede!")