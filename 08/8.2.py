a = list(map(int, input().split()))

mx = a[0]
pos_mx = 0
mn = a[0]
pos_mn = 0

for i in range(1, len(a)):
    if a[i] > mx:
        mx = a[i]
        pos_mx = i
    if a[i] < mn:
        mn = a[i]
        pos_mn = i

print("max =", mx, "(індекс", pos_mx, "), min =", mn, "(індекс", pos_mn, ")")