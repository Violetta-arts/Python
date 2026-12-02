import time


def is_prime_naive(x):
    if x < 2:
        return False
    for d in range(2, x):
        if x % d == 0:
            return False
    return True


def is_prime_sqrt(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d = d + 1
    return True


def primes_sieve(n):
    sieve = [True] * (n + 1)
    sieve[0] = False
    sieve[1] = False
    d = 2
    while d * d <= n:
        if sieve[d]:
            for mult in range(d * d, n + 1, d):
                sieve[mult] = False
        d = d + 1
    return [i for i in range(2, n + 1) if sieve[i]]


print("15.10: Пошук усіх простих до n: Наївно O(n^2) | До sqrt O(n*sqrt(n)) | Решето O(n log log n)")
print("n     | Наївно (с) | До sqrt (с) | Решето (с)")
for n in (1000, 2000, 4000):
    t0 = time.perf_counter()
    _ = [x for x in range(2, n + 1) if is_prime_naive(x)]
    t1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    _ = [x for x in range(2, n + 1) if is_prime_sqrt(x)]
    t2 = time.perf_counter() - t0

    t0 = time.perf_counter()
    primes_sieve(n)
    t3 = time.perf_counter() - t0

    print(f"{n:<5} | {t1:<10.5f} | {t2:<11.5f} | {t3:.6f}")