def ededi_tersine_yaz(n):
    menfidir = n < 0
    n = abs(n)
    ters = 0
    while n > 0:
        ters = ters * 10 + n % 10
        n //= 10
    return -ters if menfidir else ters


try:
    ters_val = int(input("Task 16 - Tersine cevirmek ucun eded daxil edin: "))
    print("Netice:", ededi_tersine_yaz(ters_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
