a = list(map(int, input().split()))

s = 0
p = 1
for x in a:
    s = s + x
    p = p * x

n = len(a)
ser = s / n

print("сума", s, "добуток", p, "n =", n, "середнє", f"{ser:.2f}")
