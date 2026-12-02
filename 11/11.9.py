def bsearch_iter(a, target):
    lo = 0
    hi = len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def bsearch_rec(a, target, lo=0, hi=None):
    if hi is None:
        hi = len(a) - 1
    if lo > hi:
        return -1
    mid = (lo + hi) // 2
    if a[mid] == target:
        return mid
    elif a[mid] < target:
        return bsearch_rec(a, target, mid + 1, hi)
    else:
        return bsearch_rec(a, target, lo, mid - 1)


arr = [1, 3, 5, 7, 9, 11]
test_values = [1, 3, 5, 7, 9, 11, 0, 4, 20]

for x in test_values:
    r1 = bsearch_iter(arr, x)
    r2 = bsearch_rec(arr, x)
    assert r1 == r2
    print("Шукаємо", x, "-> ітеративно:", r1, ", рекурсивно:", r2)

print("Усі результати збігаються!")