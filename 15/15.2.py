import time


def common_naive(a, b):
    res = []
    for x in a:
        if x in b and x not in res:
            res.append(x)
    return res


def common_opt(a, b):
    b_set = set(b)
    res = []
    seen = set()
    for x in a:
        if x in b_set and x not in seen:
            seen.add(x)
            res.append(x)
    return res


print("15.2: Наївно O(n*m) час, O(1) пам'ять | Оптимізовано O(n+m) час, O(m) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (1000, 2000, 4000):
    a = list(range(n))
    b = list(range(n // 2, n + n // 2))
    t0 = time.perf_counter()
    common_naive(a, b)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    common_opt(a, b)
    t_opt = time.perf_counter() - t0
    print(f"{n:<5} | {t_naive:<10.5f} | {t_opt:.6f}")