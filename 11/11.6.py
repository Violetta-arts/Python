def sort_desc(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] < a[j + 1]:
                temp = a[j]
                a[j] = a[j + 1]
                a[j + 1] = temp
    return a


def sort_abs(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if abs(a[j]) > abs(a[j + 1]):
                temp = a[j]
                a[j] = a[j + 1]
                a[j + 1] = temp
    return a


A = [5, 2, 9, 1, 5, 6]
print("За спаданням:", sort_desc(A))
print("За модулем:", sort_abs([-5, 2, -1, 3]))