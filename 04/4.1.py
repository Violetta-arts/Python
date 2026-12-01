n = int(input())

a = n // 1000
b = (n // 100) % 10
c = (n // 10) % 10
d = n % 10

res = d * 1000 + c * 100 + b * 10 + a
print(res)
