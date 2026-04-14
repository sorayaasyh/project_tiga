import random

angka = random.randint(1, 5)

tebakan = int(input("Tebak angka: "))

if tebakan == angka:
    print("Benar")