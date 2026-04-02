first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"]
days = []
for index, day in enumerate(first):
    days.append(f'{day}{second[index]}')

print(days)

