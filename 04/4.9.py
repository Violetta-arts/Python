n = int(input())

a = n // 10
b = n % 10

n2 = b * 10 + a
s = n + n2

print(f"{n2}, сума = {s}")