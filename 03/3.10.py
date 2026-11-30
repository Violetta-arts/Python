time = float(input())
price = float(input())
pdv_percent = float(input())

sum_no_pdv = time * price
pdv = sum_no_pdv * (pdv_percent / 100)
total = sum_no_pdv + pdv

print(f"без ПДВ: {sum_no_pdv:.2f}")
print(f"ПДВ: {pdv:.2f}")
print(f"разом: {total:.2f}")
