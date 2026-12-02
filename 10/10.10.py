def binary_iter(n):
    """Переводить число n у двійковий рядок циклом."""
    if n == 0:
        return "0"
    res = ""
    while n > 0:
        res = str(n % 2) + res
        n = n // 2
    return res


def binary_rec(n):
    """Переводить число n у двійковий рядок рекурсивно."""
    if n < 2:
        return str(n)
    return binary_rec(n // 2) + str(n % 2)


assert binary_iter(0) == "0"
assert binary_iter(1) == "1"
assert binary_iter(10) == "1010"
assert binary_iter(255) == "11111111"

assert binary_rec(0) == "0"
assert binary_rec(1) == "1"
assert binary_rec(10) == "1010"
assert binary_rec(255) == "11111111"