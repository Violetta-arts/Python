def gcd_iter(a, b):
    """Знаходить НСД чисел a і b циклом."""
    while b != 0:
        ost = a % b
        a = b
        b = ost
    return a


def gcd_rec(a, b):
    """Знаходить НСД чисел a і b рекурсивно."""
    if b == 0:
        return a
    return gcd_rec(b, a % b)


assert gcd_iter(48, 18) == 6
assert gcd_iter(17, 5) == 1
assert gcd_iter(12, 0) == 12

assert gcd_rec(48, 18) == 6
assert gcd_rec(17, 5) == 1
assert gcd_rec(12, 0) == 12