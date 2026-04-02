for value in range(50):
    if value <= 9:
        print(" ", end="")
    print("", value, end="")
    if value % 10 == 9:
        print()

print()