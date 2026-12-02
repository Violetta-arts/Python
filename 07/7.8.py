s = input()

words = s.split()
abr = ""

for w in words:
    abr = abr + w[0].upper()

print(s.title(), ",", abr)