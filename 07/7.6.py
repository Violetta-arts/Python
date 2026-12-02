s = input()
ch = input()

k = s.count(ch)
print(k, "разів, індекси", end=" ")

for i in range(len(s)):
    if s[i] == ch:
        print(i, end=" ")