import time


def has_duplicates_naive(a):
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] == a[j]:
                return True
    return False


def has_duplicates_opt(a):
    seen = set()
    for x in a:
        if x in seen:
            return True
        seen.add(x)
    return False


print("15.1: Наївно O(n^2) час, O(1) пам'ять | Оптимізовано O(n) час, O(n) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (1000, 2000, 4000):
    data = list(range(n))
    t0 = time.perf_counter()
    has_duplicates_naive(data)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    has_duplicates_opt(data)
    t_opt = time.perf_counter() - t0
    print(f"{n:<5} | {t_naive:<10.5f} | {t_opt:.6f}")
