import math


def ededin_uzunlugu(n):
    n = abs(n)
    if n == 0:
        return 1
    say = 0
    while n > 0:
        say += 1
        n //= 10
    return say


def disarium_yoxla(n):
    if n < 0:
        return False
    temp = n
    uzunluq = ededin_uzunlugu(n)
    cem = 0
    while temp > 0:
        reqem = temp % 10
        cem += reqem**uzunluq
        uzunluq -= 1
        temp //= 10
    return cem == n


try:
    disarium_val = int(input("Task 6 - Disarium yoxlanisi ucun eded daxil edin: "))
    print("Netice:", disarium_yoxla(disarium_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
