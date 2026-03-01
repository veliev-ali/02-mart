def ebob(a, b):
    while b:
        a, b = b, a % b
    return a


def ebob_ekob(a, b):
    e_bob = ebob(a, b)
    if e_bob == 0:
        return 0, 0
    e_kob = (abs(a * b)) // e_bob
    return e_bob, e_kob


try:
    ee_a = int(input("Task 13 - EBOB/EKOB ucun birinci ededi daxil edin: "))
    ee_b = int(input("Task 13 - EBOB/EKOB ucun ikinci ededi daxil edin: "))
    netice_ebob, netice_ekob = ebob_ekob(ee_a, ee_b)
    print(f"EBOB: {netice_ebob}, EKOB: {netice_ekob}")
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
