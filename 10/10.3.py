def digit_count_iter(n):
    """Рахує кількість цифр числа n циклом."""
    if n == 0:
        return 1
    k = 0
    while n > 0:
        k = k + 1
        n = n // 10
    return k


def digit_count_rec(n):
    """Рахує кількість цифр числа n рекурсивно."""
    if n < 10:
        return 1
    return 1 + digit_count_rec(n // 10)


assert digit_count_iter(0) == 1
assert digit_count_iter(7) == 1
assert digit_count_iter(70500) == 5

assert digit_count_rec(0) == 1
assert digit_count_rec(7) == 1
assert digit_count_rec(70500) == 5