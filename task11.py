def ebob(a, b):
    while b:
        a, b = b, a % b
    return a


def qarsiliqli_sade(a, b):
    return ebob(a, b) == 1


try:
    qs_a = int(input("Task 11 - Birinci ededi daxil edin: "))
    qs_b = int(input("Task 11 - Ikinci ededi daxil edin: "))
    print("Netice:", qarsiliqli_sade(qs_a, qs_b))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
