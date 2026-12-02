import time
import random


def freq_naive(a):
    res = {}
    for x in a:
        if x not in res:
            res[x] = a.count(x)
    return res


def freq_opt(a):
    res = {}
    for x in a:
        res[x] = res.get(x, 0) + 1
    return res


print("15.4: Наївно O(n^2) час, O(n) пам'ять | Оптимізовано O(n) час, O(n) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (1000, 2000, 4000):
    data = [random.randint(1, n // 2) for _ in range(n)]
    t0 = time.perf_counter()
    freq_naive(data)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    freq_opt(data)
    t_opt = time.perf_counter() - t0
    print(f"{n:<5} | {t_naive:<10.5f} | {t_opt:.6f}")