a = list(map(int, input().split()))
k = int(input())

for i in range(k):
    first = a.pop(0)
    a.append(first)

print(a)