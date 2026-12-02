import time


def fib_iter(n):
    """Знаходить n-те число Фібоначчі циклом."""
    if n < 2:
        return n
    a = 0
    b = 1
    for i in range(2, n + 1):
        c = a + b
        a = b
        b = c
    return b


def fib_naive(n):
    """Звичайна повільна рекурсія для чисел Фібоначчі."""
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


memo = {}


def fib_rec(n):
    """Рекурсія з запам'ятовуванням результатів у словник."""
    if n < 2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib_rec(n - 1) + fib_rec(n - 2)
    return memo[n]


assert fib_iter(0) == 0
assert fib_iter(1) == 1
assert fib_iter(10) == 55
assert fib_iter(30) == 832040

assert fib_rec(0) == 0
assert fib_rec(1) == 1
assert fib_rec(10) == 55
assert fib_rec(30) == 832040

t1 = time.time()
fib_naive(35)
t2 = time.time()

t3 = time.time()
fib_rec(35)
t4 = time.time()

print("Наївний час:", round(t2 - t1, 4), "с")
print("З мемоізацією:", round(t4 - t3, 6), "с")