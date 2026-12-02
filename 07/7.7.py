s = input()

cifry = "0123456789"
res = ""
k = 0

for c in s:
    if c in cifry:
        res = res + "#"
        k = k + 1
    else:
        res = res + c

print(res, "замін", k)