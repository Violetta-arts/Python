a = list(map(int, input().split()))

res = []
udaleno = 0

for x in a:
    if x >= 0:
        res.append(x)
    else:
        udaleno = udaleno + 1

print(res, ", видалено", udaleno)