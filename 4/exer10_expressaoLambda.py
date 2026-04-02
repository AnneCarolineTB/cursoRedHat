
def deliver():
    return lambda x, y: x + y


f = deliver()
print(f(10, 4))
print(f(5, 20))
