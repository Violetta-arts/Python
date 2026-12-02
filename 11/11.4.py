max_depth = 0


def merge(left, right):
    res = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            res.append(left[i])
            i = i + 1
        else:
            res.append(right[j])
            j = j + 1
    while i < len(left):
        res.append(left[i])
        i = i + 1
    while j < len(right):
        res.append(right[j])
        j = j + 1
    return res


def merge_sort(a, depth=1):
    global max_depth
    if depth > max_depth:
        max_depth = depth
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid], depth + 1)
    right = merge_sort(a[mid:], depth + 1)
    return merge(left, right)


tests = [
    ("A", [5, 2, 9, 1, 5, 6]),
    ("B", [1, 2, 3, 4, 5]),
    ("C", [5, 4, 3, 2, 1]),
    ("D", []),
    ("E", [7]),
]

for name, data in tests:
    max_depth = 0
    res = merge_sort(data)
    print(name, ":", res, "| глибина рекурсії:", max_depth)