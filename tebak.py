import random

print("Haiii, ayo main tebak2 an")
print("Tebak2 an angka yuk")

angka = random.randint(1, 10000)
benar = False

while not benar:
    tebak = input("Tebak Angka dari 1 - 10000: ")

    # Validasi input angka
    if not tebak.isdigit():
        print("Masukkan angka yang valid.")
        continue

    tebak = int(tebak)

    if tebak == angka:
        print("Benarrr angka tersembunyi itu adalah :", angka)
        benar = True
    elif tebak < angka:
        print("📉 Terlalu kecil, coba angka yang lebih besar.")
    else:  # tebak > angka
        print("📈 Terlalu besar, coba angka yang lebih kecil.")