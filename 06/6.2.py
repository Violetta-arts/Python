n = int(input())

k = 0
parni = 0
while n > 0:
    c = n % 10
    k = k + 1
    if c % 2 == 0:
        parni = parni + 1
    n = n // 10

print("цифр =", k, "парних =", parni)