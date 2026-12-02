s = input().lower()

golosni = "аеєиіїоуюя"
prygolosni = "бвгґджзйклмнпрстфхцчшщ"

g = 0
p = 0
inshi = 0

for c in s:
    if c in golosni:
        g = g + 1
    elif c in prygolosni:
        p = p + 1
    else:
        inshi = inshi + 1

print("голосних", g, "приголосних", p, "інших", inshi)