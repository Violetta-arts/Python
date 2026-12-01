n = int(input())

a = 0
b = 1
s = 0
for i in range(n):
    print(a, end=" ")
    s = s + a
    c = a + b
    a = b
    b = c

print("сума =", s)