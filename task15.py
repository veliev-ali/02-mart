def ebob(a, b):
    while b:
        a, b = b, a % b
    return a


def kesri_sadelesdir(suret, mexrec):
    if mexrec == 0:
        return "Mexrec 0 ola bilmez"
    ortaq_bolen = ebob(abs(suret), abs(mexrec))
    return suret // ortaq_bolen, mexrec // ortaq_bolen


try:
    suret_val = int(input("Task 15 - Kesrin suretini daxil edin: "))
    mexrec_val = int(input("Task 15 - Kesrin mexrecini daxil edin: "))
    yeni_suret, yeni_mexrec = kesri_sadelesdir(suret_val, mexrec_val)
    print(f"Netice: {yeni_suret}/{yeni_mexrec}")
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
except TypeError:
    print("Xeta: Mexrec 0 ola bilmez.")
