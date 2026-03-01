def quvvet_sertini_yoxla(n, k):
    return (k**k) == n


try:
    n_val = int(input("Task 3 - n ededini daxil edin: "))
    k_val = int(input("Task 3 - k ededini daxil edin: "))
    print("Netice:", quvvet_sertini_yoxla(n_val, k_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
