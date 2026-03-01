def ededin_uzunlugu(n):
    n = abs(n)
    if n == 0:
        return 1
    say = 0
    while n > 0:
        say += 1
        n //= 10
    return say


try:
    uzunluq_val = int(input("Task 5 - Uzunlugunu tapmaq ucun eded daxil edin: "))
    print("Netice:", ededin_uzunlugu(uzunluq_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
