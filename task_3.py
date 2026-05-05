res = sorted([n for n in range(1005, 147871) if '1' not in str(n) and max(map(int, str(n))) - min(map(int, str(n))) < 4], reverse=True)
print(len(res), res[24])