import random

print('''
************************************************
**Selamat Datang Di Game Gunting, Batu, Kertas**
************************************************
''')

pilihan = ["gunting", "batu", "kertas"]

while True: 
    pemain = input("Pilih (gunting, batu, kertas)").lower()
    if pemain not in pilihan :
        print("pilihan tidak tesedia")
        continue
    komputer = random.choice(pilihan)
    if pemain == komputer:
        print(f"Waduhhh, karena sama sama memilih {pemain} akhirnya seri")
    elif (pemain == "gunting" and komputer == "kertas") or \
            (pemain == "kertas" and komputer == "batu") or \
            (pemain == "batu" and komputer == "gunting"):
        print(f"Horeee, dengan {pemain} kamu menang, karena komputernya memilih {komputer}")
    else:
        print(f"Bodoh, Karena Memilih {pemain} kamu kalah, Sedangkan komputernya memilih {komputer}")

    lagi = input("Lagi? (y/n)")
    if lagi.lower() != "y":
        break