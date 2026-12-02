s = input()

max_c = ""
max_k = 0

for c in s:
    if c != " ":
        k = s.count(c)
        if k > max_k:
            max_k = k
            max_c = c

print(max_c, ",", max_k, "разів")