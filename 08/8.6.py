a = list(map(int, input().split()))
old_id = id(a)

for i in range(len(a) // 2):
    temp = a[i]
    a[i] = a[len(a) - 1 - i]
    a[len(a) - 1 - i] = temp

print(a)
print("той самий список:", id(a) == old_id)