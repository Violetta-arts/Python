s = input()
k = int(input())

low = "abcdefghijklmnopqrstuvwxyz"
high = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
res = ""

for c in s:
    if c in low:
        pos = low.index(c)
        new_pos = (pos + k) % 26
        res = res + low[new_pos]
    elif c in high:
        pos = high.index(c)
        new_pos = (pos + k) % 26
        res = res + high[new_pos]
    else:
        res = res + c

print(res)