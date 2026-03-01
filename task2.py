def qismet_cutdurmu(a, b):
    if b == 0:
        return False
    qismet = a // b
    return qismet % 2 == 0


try:
    a_val = int(input("Task 2 - a ededini daxil edin: "))
    b_val = int(input("Task 2 - b ededini daxil edin: "))
    print("Netice:", qismet_cutdurmu(a_val, b_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
