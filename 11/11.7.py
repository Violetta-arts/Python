def linear_search(a, target):
    porivnyan = 0
    for i in range(len(a)):
        porivnyan = porivnyan + 1
        if a[i] == target:
            return i, porivnyan
    return -1, porivnyan


A = [5, 2, 9, 1, 5, 6]

idx1, p1 = linear_search(A, 9)
print("A, 9 -> індекс", idx1, "(", p1, "порівняння)")

idx2, p2 = linear_search(A, 100)
print("A, 100 ->", idx2, "(", p2, "порівнянь)")