def digit_sum_iter(n):
    """Знаходить суму цифр числа n циклом."""
    s = 0
    while n > 0:
        s = s + (n % 10)
        n = n // 10
    return s


def digit_sum_rec(n):
    """Знаходить суму цифр числа n рекурсивно."""
    if n < 10:
        return n
    return (n % 10) + digit_sum_rec(n // 10)


assert digit_sum_iter(0) == 0
assert digit_sum_iter(7) == 7
assert digit_sum_iter(12345) == 15

assert digit_sum_rec(0) == 0
assert digit_sum_rec(7) == 7
assert digit_sum_rec(12345) == 15