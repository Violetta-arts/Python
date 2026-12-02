import time


def fib_naive(n):
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


def fib_iter(n):
    if n < 2:
        return n
    a = 0
    b = 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


print("15.6: Наївно O(2^n) час, O(n) стек | Оптимізовано O(n) час, O(1) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (25, 30, 32):
    t0 = time.perf_counter()
    fib_naive(n)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    fib_iter(n)
    t_opt = time.perf_counter() - t0
    print(f"{n:<5} | {t_naive:<10.5f} | {t_opt:.6f}")