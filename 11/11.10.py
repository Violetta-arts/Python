import random
import time


def selection_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        mi = i
        for j in range(i + 1, n):
            if a[j] < a[mi]:
                mi = j
        a[i], a[mi] = a[mi], a[i]
    return a


def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j = j - 1
        a[j + 1] = key
    return a


def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def merge(x, y):
    res = []
    i = 0
    j = 0
    while i < len(x) and j < len(y):
        if x[i] <= y[j]:
            res.append(x[i])
            i = i + 1
        else:
            res.append(y[j])
            j = j + 1
    res = res + x[i:] + y[j:]
    return res


def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    return merge(merge_sort(a[:mid]), merge_sort(a[mid:]))


def quick_sort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    less = []
    equal = []
    greater = []
    for x in a:
        if x < pivot:
            less.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            greater.append(x)
    return quick_sort(less) + equal + quick_sort(greater)


data = []
for i in range(2000):
    data.append(random.randint(1, 10000))

algos = [
    ("вибором", selection_sort),
    ("вставками", insertion_sort),
    ("бульбашкою", bubble_sort),
    ("злиттям", merge_sort),
    ("швидке", quick_sort),
    ("sorted()", sorted),
]

print("Алгоритм        | Час (сек)")
print("----------------|----------")
for name, func in algos:
    t1 = time.time()
    func(data)
    t2 = time.time()
    print(f"{name:<15} | {t2 - t1:.4f} с")