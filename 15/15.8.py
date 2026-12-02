import time


def two_sum_naive(a, target):
    n = len(a)
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] + a[j] == target:
                return a[i], a[j]
    return None


def two_sum_opt(a, target):
    seen = {}
    for x in a:
        need = target - x
        if need in seen:
            return need, x
        seen[x] = True
    return None


print("15.8: Наївно O(n^2) час, O(1) пам'ять | Оптимізовано O(n) час, O(n) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (1000, 2000, 4000):
    data = list(range(n))
    t0 = time.perf_counter()
    two_sum_naive(data, -1)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    two_sum_opt(data, -1)
    t_opt = time.perf_counter() - t0
    print(f"{n:<5} | {t_naive:<10.5f} | {t_opt:.6f}")