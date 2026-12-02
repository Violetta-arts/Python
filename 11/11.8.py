def binary_search_iter(a, target):
    lo = 0
    hi = len(a) - 1
    mids = []
    while lo <= hi:
        mid = (lo + hi) // 2
        mids.append(mid)
        if a[mid] == target:
            return mid, mids
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, mids


arr = [1, 3, 5, 7, 9, 11]
idx, checked = binary_search_iter(arr, 9)
print("mid:", checked, "-> індекс", idx)

idx2, checked2 = binary_search_iter(arr, 4)
print("mid:", checked2, "-> індекс", idx2)
