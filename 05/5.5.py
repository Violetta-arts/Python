a = int(input())
b = int(input())
c = int(input())

if a + b <= c or a + c <= b or b + c <= a:
    print("не трикутник")
elif a == b and b == c:
    print("рівносторонній")
elif a == b or b == c or a == c:
    print("рівнобедрений")
else:
    print("різносторонній")