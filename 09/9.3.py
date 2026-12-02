m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

for j in range(n):
    for i in range(m):
        print(f"{a[i][j]:4d}", end="")
    print()