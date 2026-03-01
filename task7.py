def curzon_yoxla(n):
    if n < 0:
        return False
    return (2**n + 1) % (2 * n + 1) == 0


try:
    curzon_val = int(input("Task 7 - Curzon yoxlanisi ucun eded daxil edin: "))
    print("Netice:", curzon_yoxla(curzon_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
