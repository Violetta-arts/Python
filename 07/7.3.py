s = input().lower()

bukvy = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz0123456789"
t = ""

for c in s:
    if c in bukvy:
        t = t + c

if t == t[::-1]:
    print("так")
else:
    print("ні")