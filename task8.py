def kempner(n):
    if n <= 1:
        return 1
    faktorial = 1
    for i in range(1, n + 1):
        faktorial *= i
        if faktorial % n == 0:
            return i
    return n


try:
    kempner_val = int(input("Task 8 - Kempner funksiyasi ucun eded daxil edin: "))
    print("Netice:", kempner(kempner_val))
except ValueError:
    print("Xeta: Zehmet olmasa duzgun tam eded daxil edin.")
