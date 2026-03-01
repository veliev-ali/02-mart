import math


def kokalti_yoxla(n):
    n = abs(n)
    if n < 10:
        return math.sqrt(n * 2) > 3
    sonuncu = n % 10
    birinci = n
    while birinci >= 10:
        birinci //= 10
    cem = birinci + sonuncu
    return math.sqrt(cem) > 3


try:
    kokalti_val = int(input("Task 10 - Kokalti yoxlanisi ucun eded daxil edin: "))
    print("Netice:", kokalti_yoxla(kokalti_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
