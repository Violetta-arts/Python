m, n = map(int, input().split())
a = []
for i in range(m):
    a.append(list(map(int, input().split())))

print("рядки:", end=" ")
for i in range(m):
    s = 0
    for j in range(n):
        s = s + a[i][j]
    print(s, end=" ")

print()
print("стовпці:", end=" ")
for j in range(n):
    s = 0
    for i in range(m):
        s = s + a[i][j]
    print(s, end=" ")