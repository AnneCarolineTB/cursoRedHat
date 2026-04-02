def addn(theMap, number):
    for i in theMap.keys():
        theMap[i] = theMap[i] + number


h = {'a': 20, 'b': 5, 'c': 50}
print(h)
addn(h, 10)
print(h)