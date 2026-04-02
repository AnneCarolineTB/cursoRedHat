def deliver(a, b):
    def addthem():
        return a + b
    return addthem


f = deliver(150, 50)
print(f())
