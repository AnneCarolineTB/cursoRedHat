def deliver():
    def addthem(a, b):
        return a + b
    return addthem

f = deliver()
print(f(20, 4))
print(f(15, 20))