def insertion_sort(arr):
    a = arr[:]
    porivnyan = 0
    zsuviv = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            porivnyan = porivnyan + 1
            if a[j] > key:
                a[j + 1] = a[j]
                zsuviv = zsuviv + 1
                j = j - 1
            else:
                break
        a[j + 1] = key
    return a, porivnyan, zsuviv


tests = [
    ("A", [5, 2, 9, 1, 5, 6]),
    ("B", [1, 2, 3, 4, 5]),
    ("C", [5, 4, 3, 2, 1]),
    ("D", []),
    ("E", [7]),
]

for name, data in tests:
    res, p, z = insertion_sort(data)
    print(name, ":", res, "| порівнянь:", p, "| зсувів:", z)

print("Пояснення: на відсортованому B цикл while одразу зупиняється (O(n)), а на зворотному C кожен елемент зсувається до самого початку (O(n^2)).")