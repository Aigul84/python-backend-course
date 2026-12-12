items = []
while True:
    line = input().strip()
    if not line:
       break
    parts = line.split()
    if len(parts) !=3:
        print("Ошибка: введите 'название цена количество'.")
        continue
    name, price_str, qty_str = parts

    try:
      price = float(price_str)
      qty = int(qty_str) if qty_str.isdigit() else float(qty_str)
    except ValueError:
       print("Ошибка: цена и количество должны быть числами.")
       continue

    if price <= 0 or qty <= 0:
       print("Ошибка: цена и количество должно быть больше 0.")
       continue

    items.append((name, price, qty, price*qty))

print("ЧЕК")
total = 0.0
for name, price, qty, item_total in items:
   total += item_total
   print(f"{name}: {price:.2f} * {qty} = {item_total:.2f} тг")

if total >= 30000:
   discount = total * 0.10
elif total >= 10000:
   discount = total * 0.05
else: 
   discount = 0.0

final_total = total - discount 

print("_" * 3)
print(f"Итого: {total:2f} тг")
print(f"Скидка ({int(discount)})")
print(f"К оплате: {final_total:.2f}")