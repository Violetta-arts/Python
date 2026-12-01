n = int(input())

k = 0
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
        k = k + 1

print("(", k, "дільників)")