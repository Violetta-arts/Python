def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    prohodiv = 0
    porivnyan = 0
    obminiv = 0
    for i in range(n - 1):
        prohodiv = prohodiv + 1
        swapped = False
        for j in range(n - 1 - i):
            porivnyan = porivnyan + 1
            if a[j] > a[j + 1]:
                temp = a[j]
                a[j] = a[j + 1]
                a[j + 1] = temp
                obminiv = obminiv + 1
                swapped = True
        if not swapped:
            break
    return a, prohodiv, porivnyan, obminiv


tests = [
    ("A", [5, 2, 9, 1, 5, 6]),
    ("B", [1, 2, 3, 4, 5]),
    ("C", [5, 4, 3, 2, 1]),
    ("D", []),
    ("E", [7]),
]

for name, data in tests:
    res, pr, p, o = bubble_sort(data)
    print(name, ":", res, "| проходів:", pr, "| порівнянь:", p, "| обмінів:", o)
