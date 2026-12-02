def reverse_number_iter(n):
    """Перевертає число n циклом."""
    rev = 0
    while n > 0:
        rev = rev * 10 + (n % 10)
        n = n // 10
    return rev


def reverse_number_rec(n, rev=0):
    """Перевертає число n рекурсивно."""
    if n == 0:
        return rev
    return reverse_number_rec(n // 10, rev * 10 + (n % 10))


assert reverse_number_iter(12345) == 54321
assert reverse_number_iter(7) == 7
assert reverse_number_iter(1200) == 21

assert reverse_number_rec(12345) == 54321
assert reverse_number_rec(7) == 7
assert reverse_number_rec(1200) == 21