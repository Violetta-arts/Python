import time
import random
import heapq


def top_k_naive(arr, k):
    a = arr[:]
    res = []
    for _ in range(min(k, len(a))):
        mx = max(a)
        res.append(mx)
        a.remove(mx)
    return res


def top_k_sort(arr, k):
    return sorted(arr, reverse=True)[:k]


def top_k_heap(arr, k):
    return heapq.nlargest(k, arr)


print("15.9: Наївно O(k*n) | Сортування O(n log n) | heapq O(n log k)")
for k in (10, 1000):
    print(f"\n--- Експеримент при k = {k} ---")
    print("n     | Наївно (с) | sorted (с) | heapq (с)")
    for n in (1000, 2000, 4000):
        data = [random.randint(1, 100000) for _ in range(n)]
        t0 = time.perf_counter()
        top_k_naive(data, k)
        t1 = time.perf_counter() - t0

        t0 = time.perf_counter()
        top_k_sort(data, k)
        t2 = time.perf_counter() - t0

        t0 = time.perf_counter()
        top_k_heap(data, k)
        t3 = time.perf_counter() - t0

        print(f"{n:<5} | {t1:<10.5f} | {t2:<10.5f} | {t3:.6f}")