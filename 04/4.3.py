m = int(input())

dni = m // 1440
ost = m % 1440
chasy = ost // 60
minuty = ost % 60

print(dni, "діб", chasy, "год", minuty, "хв")