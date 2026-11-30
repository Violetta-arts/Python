sec = int(input())

hours = sec // 3600
ost = sec % 3600
minutes = ost // 60
seconds = ost % 60

print(f"{hours}:{minutes:02d}:{seconds:02d}")
