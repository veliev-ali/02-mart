import math


def sade_dirmi(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def moran_yoxla(n):
    if n <= 0:
        return "non-Moran"
    temp = n
    reqem_cemi = 0
    while temp > 0:
        reqem_cemi += temp % 10
        temp //= 10

    if n % reqem_cemi != 0:
        return "non-Moran"

    qismet = n // reqem_cemi
    if sade_dirmi(qismet):
        return "Moran"
    return "non-Moran"


try:
    moran_val = int(input("Task 9 - Moran yoxlanisi ucun eded daxil edin: "))
    print("Netice:", moran_yoxla(moran_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
