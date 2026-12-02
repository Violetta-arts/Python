m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

for i in range(m - 1):
    for k in range(m - 1 - i):
        if sum(a[k]) > sum(a[k + 1]):
            temp = a[k]
            a[k] = a[k + 1]
            a[k + 1] = temp

for i in range(m):
    for j in range(n):
        print(f"{a[i][j]:4d}", end="")
    print()