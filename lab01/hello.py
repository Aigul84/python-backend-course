from datetime import datetime

name = input("Введите имя: ")
birth_year = int(input("Введите год рождения: "))

current_year = datetime.now().year
age = current_year - birth_year

print(f"Привет, {name}!")
print(f"На конец {current_year} года тебе будет {age} лет.")