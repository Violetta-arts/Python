m, k1 = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

k2, n = map(int, input().split())
b = []
for i in range(k2):
    b.append(list(map(int, input().split())))

if k1 != k2:
    print("помилка: несумісні розміри")
else:
    for i in range(m):
        for j in range(n):
            s = 0
            for t in range(k1):
                s = s + a[i][t] * b[t][j]
            print(f"{s:4d}", end="")
        print()