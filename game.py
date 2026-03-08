import random

welcomeMessege = "Welcome TO Marmut Game"
print("****************************")
print(f"** {welcomeMessege} **")
print("****************************")

# acak angka
curutP = random.randint(1,10)

# generate goa
bentuk_goa = "|_|"
goa_kosong = [bentuk_goa] * 10 # goa kosong
# membuat goa kosong yang original agar tidak mengganggu nilai goa yang asli/original (memutuskan hubungan kedua variabel)
goa = goa_kosong.copy() # tempat curut berada
goa[curutP - 1] = "|0_0|"

nama = input("masukan nama : ")
print(f'''Halo {nama} Selamat Datang di Marmut Game,
coba lihat goa di bawah ini
{goa_kosong}
''')
tebakan = input(f'''Menurut {nama} berada di nomor berapakah Curutnya berada
[1 / 2 / 3 / 4 / 5 / 6 / 7 / 8 / 9 / 10] : ''')

# jika inputan bukan angka/integer
if not tebakan.isdigit():
    print("Maaf, input tidak valid. Silakan coba lagi.")

tebakan = int(tebakan)

# validasi pilihan
validasi = input("Apakah Kamu Yakin Dengan Pilihan Ini? (y/n)")

if validasi == "n":
    print(f"Baiklah Kalau Begitu, Program dihrntikan ya {nama}")
    exit()
elif validasi == "y":
    if tebakan == curutP :
        print(f" \n {goa}")
        print(f"Benar Curutnya ada di goa nomor {tebakan}")
    else:
        print(f" \n {goa}")
        print(f"Salah Yang benar curutnya ada di goa ke {curutP}")
else:
    print("Pilihan Tidak Valid")