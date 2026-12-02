m, n = map(int, input().split())
a = []
for i in range(n):
    a.append(list(map(int, input().split())))

for i in range(n):
    for j in range(n):
        print(f"{a[n - 1 - j][i]:4d}", end="")
    print()