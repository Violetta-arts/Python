import math

a = int(input())
b = int(input())

nsd = math.gcd(a, b)
nsk = (a * b) // nsd

print(f"НСД = {nsd}, НСК = {nsk}")
