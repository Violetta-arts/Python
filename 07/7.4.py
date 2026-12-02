s = input()

words = s.split()
longest = ""

for w in words:
    if len(w) > len(longest):
        longest = w

print(len(words), "слова, найдовше", longest)