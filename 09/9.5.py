m, n = map(int, input().split())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))

vyshche = 0
nyzhche = 0
for i in range(n):
    for j in range(n):
        if i < j:
            vyshche = vyshche + a[i][j]
        elif i > j:
            nyzhche = nyzhche + a[i][j]

print("вище =", vyshche, ", нижче =", nyzhche)