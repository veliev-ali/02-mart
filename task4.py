import math


def pronic_yoxla(p):
    if p < 0:
        return "heteromecic"
    n = int(math.sqrt(p))
    if n * (n + 1) == p:
        return "pronic"
    return "heteromecic"


try:
    p_val = int(input("Task 4 - Pronic yoxlanisi ucun eded daxil edin: "))
    print("Netice:", pronic_yoxla(p_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
