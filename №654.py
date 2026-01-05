def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False
print("Вхідні дані:")
year1 = int(input())
year2 = int(input())

print("Вихідні дані:")
print(is_leap_year(year1))
print(is_leap_year(year2))
