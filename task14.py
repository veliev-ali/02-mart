def sirala_uc_eded(a, b, c):
    if a > b:
        a, b = b, a
    if a > c:
        a, c = c, a
    if b > c:
        b, c = c, b
    return a, b, c


try:
    s1 = int(input("Task 14 - Birinci ededi daxil edin: "))
    s2 = int(input("Task 14 - Ikinci ededi daxil edin: "))
    s3 = int(input("Task 14 - Ucuncu ededi daxil edin: "))
    print("Netice (artan sira):", sirala_uc_eded(s1, s2, s3))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
