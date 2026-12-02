m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

r1, r2 = map(int, input().split())
c1, c2 = map(int, input().split())

temp = a[r1]
a[r1] = a[r2]
a[r2] = temp

for i in range(m):
    t = a[i][c1]
    a[i][c1] = a[i][c2]
    a[i][c2] = t

for i in range(m):
    for j in range(n):
        print(f"{a[i][j]:4d}", end="")
    print()