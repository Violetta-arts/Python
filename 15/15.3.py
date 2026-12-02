import time


def build_str_naive(n):
    s = ""
    for i in range(n):
        keep = s
        s = keep + "a"
    return s


def build_str_opt(n):
    parts = []
    for i in range(n):
        parts.append("a")
    return "".join(parts)


print("15.3: Наївно O(n^2) час, O(n) пам'ять | Оптимізовано O(n) час, O(n) пам'ять")
print("n     | Наївно (с) | Оптимізовано (с)")
for n in (1000, 2000, 4000):
    t0 = time.perf_counter()
    build_str_naive(n * 5)
    t_naive = time.perf_counter() - t0

    t0 = time.perf_counter()
    build_str_opt(n * 5)
    t_opt = time.perf_counter() - t0
    print(f"{n * 5:<5} | {t_naive:<10.5f} | {t_opt:.6f}")