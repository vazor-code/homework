res = [n for n in range(1305, 14064) if (n % 2 == 0 or n % 3 == 0) and n % 7 != 0 and n % 11 != 0 and n % 17 != 0 and n % 23 != 0]
print(len(res), max(res))
