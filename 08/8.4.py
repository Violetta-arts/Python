a = list(map(int, input().split()))

s_parni = 0
s_neparni = 0

for i in range(len(a)):
    if i % 2 == 0:
        s_parni = s_parni + a[i]
    else:
        s_neparni = s_neparni + a[i]

print("парні індекси", s_parni, "непарні", s_neparni)