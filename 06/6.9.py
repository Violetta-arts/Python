n = int(input())

count = 0
for x in range(2, n + 1):
    k = 0
    d = 2
    while d * d <= x:
        if x % d == 0:
            k = k + 1
        d = d + 1
    if k == 0:
        print(x, end=" ")
        count = count + 1

print("(", count, "чисел)")