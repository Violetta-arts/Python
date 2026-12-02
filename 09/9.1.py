m, n = map(int, input().split())
a = []
for i in range(m):
    row = list(map(int, input().split()))
    a.append(row)

s = 0
mx = a[0][0]
mx_i = 0
mx_j = 0
mn = a[0][0]
mn_i = 0
mn_j = 0

for i in range(m):
    for j in range(n):
        s = s + a[i][j]
        if a[i][j] > mx:
            mx = a[i][j]
            mx_i = i
            mx_j = j
        if a[i][j] < mn:
            mn = a[i][j]
            mn_i = i
            mn_j = j

print(f"max={mx} ({mx_i},{mx_j}), min={mn} ({mn_i},{mn_j}), сума={s}")
