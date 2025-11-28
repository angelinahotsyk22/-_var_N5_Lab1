import math


R = float(input("Введіть радіус більшої основи R: "))
r = float(input("Введіть радіус меншої основи r: "))
H = float(input("Введіть висоту H: "))


l = math.sqrt((R - r)**2 + H**2)


S = math.pi * (R**2 + r**2) + math.pi * (R + r) * l


print(f"Площа повної поверхні зрізаного конуса: {S:.3f}")
