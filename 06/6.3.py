n = int(input())

mx = 0
mn = 9
while n > 0:
    c = n % 10
    if c > mx:
        mx = c
    if c < mn:
        mn = c
    n = n // 10

print("max =", mx, "min =", mn)