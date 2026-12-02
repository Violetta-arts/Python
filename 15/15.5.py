import time
import random


def binary_search(a, target):
    lo = 0
    hi = len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return True
        elif a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


print("15.5: Наївно O(q*n) | Сорт.+двійковий O((n+q)log n) | set O(n+q)")
print("n     | Наївно (с) | Двійковий (с) | set (с)")
for n in (1000, 2000, 4000):
    data = [random.randint(1, n * 2) for _ in range(n)]
    queries = [random.randint(1, n * 2) for _ in range(1000)]

    t0 = time.perf_counter()
    for q in queries:
        _ = q in data
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    s_data = sorted(data)
    for q in queries:
        binary_search(s_data, q)
    t_bin = time.perf_counter() - t0

    t0 = time.perf_counter()
    set_data = set(data)
    for q in queries:
        _ = q in set_data
    t_set = time.perf_counter() - t0

    print(f"{n:<5} | {t_naive:<10.5f} | {t_bin:<13.5f} | {t_set:.6f}")