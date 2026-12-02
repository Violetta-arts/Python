def factorial_iter(n):
    """Обчислює факторіал числа n циклом."""
    res = 1
    for i in range(1, n + 1):
        res = res * i
    return res


def factorial_rec(n):
    """Обчислює факторіал числа n рекурсивно."""
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)


assert factorial_iter(0) == 1
assert factorial_iter(5) == 120
assert factorial_iter(10) == 3628800

assert factorial_rec(0) == 1
assert factorial_rec(5) == 120
assert factorial_rec(10) == 3628800
