import math

a = float(input())
b = float(input())

c = math.hypot(a, b)
p = a + b + c
s = (a * b) / 2

print(f"c = {c:.2f}, P = {p:.2f}, S = {s:.2f}")
