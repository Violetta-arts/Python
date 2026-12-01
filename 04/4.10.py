d = int(input())

den = d // 10000
mes = (d // 100) % 100
god = d % 100

print(f"{den:02d}.{mes:02d}.20{god:02d}")