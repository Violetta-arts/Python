a = float(input())
b = float(input())
c = float(input())

if a == 0:
    if b == 0:
        print("коренів немає")
    else:
        x = -c / b
        print("лінійне: x =", x)
else:
    d = b * b - 4 * a * c
    if d > 0:
        x1 = (-b + d ** 0.5) / (2 * a)
        x2 = (-b - d ** 0.5) / (2 * a)
        print("x1 =", x1, "x2 =", x2)
    elif d == 0:
        x = -b / (2 * a)
        print("x =", x)
    else:
        print("коренів немає")