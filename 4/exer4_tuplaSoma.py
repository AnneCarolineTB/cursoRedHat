def get_sum_avg(*args):
    total = sum(args)
    return(total, total/len(args))


total, avg = get_sum_avg(10, 5, 3)
print(f"soma de 10, 5, 3 é {total}, média é {avg}")
avg, total = get_sum_avg(17, 10, 3, 5, 1, 6)
print(f"soma de 17, 10, 3, 5, 1, 6 é {total}, média é {avg}")