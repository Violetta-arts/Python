def list_sum_iter(a):
    """Обчислює суму елементів списку циклом."""
    s = 0
    for x in a:
        s = s + x
    return s


def list_sum_rec(a):
    """Обчислює суму елементів списку рекурсивно."""
    if len(a) == 0:
        return 0
    return a[0] + list_sum_rec(a[1:])


assert list_sum_iter([]) == 0
assert list_sum_iter([5]) == 5
assert list_sum_iter([1, 2, 3, 4]) == 10

assert list_sum_rec([]) == 0
assert list_sum_rec([5]) == 5
assert list_sum_rec([1, 2, 3, 4]) == 10