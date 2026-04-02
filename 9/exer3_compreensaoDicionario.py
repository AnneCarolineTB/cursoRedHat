def fact(p):
    ans = p
    while (p > 2):
        p -= 1
        ans *= p
    return ans

dictionary = dict([(x, fact(x)) for x in range(1, 11)])
print(dictionary)
print(dictionary[5] * dictionary[6])