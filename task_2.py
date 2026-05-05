res = [n for n in range(1529, 9483) if n % 4 == 1 and n % 5 == 3]
print(min(res), sum(res))
