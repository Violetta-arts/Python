def power_iter(a, n):
    """Підносить a до степеня n циклом."""
    res = 1
    for i in range(n):
        res = res * a
    return res


def power_rec(a, n):
    """Підносить a до степеня n рекурсивно."""
    if n == 0:
        return 1
    if n % 2 == 0:
        half = power_rec(a, n // 2)
        return half * half
    return a * power_rec(a, n - 1)


assert power_iter(2, 10) == 1024
assert power_iter(5, 0) == 1
assert power_iter(3, 4) == 81

assert power_rec(2, 10) == 1024
assert power_rec(5, 0) == 1
assert power_rec(3, 4) == 81