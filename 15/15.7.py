import time
from collections import deque


def prepend_naive(n):
    a = []
    for x in range(n):
        a.insert(0, x)
    return a


def prepend_reverse(n):
    a = []
    for x in range(n):
        a.append(x)
    a.reverse()
    return a


def prepend_deque(n):
    d = deque()
    for x in range(n):
        d.appendleft(x)
    return list(d)


print("15.7: insert(0) O(n^2) | append+reverse O(n) | deque O(n)")
print("n     | insert(0)  | append+rev | deque (с)")
for n in (1000, 2000, 4000):
    t0 = time.perf_counter()
    prepend_naive(n * 5)
    t1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    prepend_reverse(n * 5)
    t2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    prepend_deque(n * 5)
    t3 = time.perf_counter() - t0

    print(f"{n * 5:<5} | {t1:<10.5f} | {t2:<10.6f} | {t3:.6f}")