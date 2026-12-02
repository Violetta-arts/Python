n = int(input())

s = 0
p = 1
while n > 0:
    c = n % 10
    s = s + c
    p = p * c
    n = n // 10

print("сума =", s, "добуток =", p)
