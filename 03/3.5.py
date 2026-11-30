import math

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

dx = x2 - x1
dy = y2 - y1
d = math.hypot(dx, dy)

print(f"d = {d:.2f}")
