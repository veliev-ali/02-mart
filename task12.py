import math


def sade_dirmi(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def hiper_sade(n):
    if n <= 0:
        return False
    while n > 0:
        if not sade_dirmi(n):
            return False
        n //= 10
    return True


try:
    hiper_val = int(input("Task 12 - Hiper-sade yoxlanisi ucun eded daxil edin: "))
    print("Netice:", hiper_sade(hiper_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
