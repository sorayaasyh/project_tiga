import random

angka = random.randint(1, 5)

while True:
    tebakan = int(input("Tebak angka: "))

    if tebakan == angka:
        print("Benar 🎉")
        break
    elif tebakan < angka:
        print("Terlalu kecil")
    else:
        print("Terlalu besar")