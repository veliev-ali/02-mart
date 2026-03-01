import math


def cem_cut_ve_ya_tek():
    cem = 0
    while True:
        try:
            n = int(input("Task 1 - Natural eded daxil edin (-1 cixis ucundur): "))
            if n == -1:
                break
            if n > 0:
                cem += n
        except ValueError:
            print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")

    if cem % 2 == 0:
        return "Cut"
    return "Tek"


print(cem_cut_ve_ya_tek())
