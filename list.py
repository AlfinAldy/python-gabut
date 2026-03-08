    # contoh pengggunaan tipe data list
# mendefinisikan nilai, menghitung total nilai, mengihtung total siswa/data, rata -rata nilai, dan mencari nilai tertinggi dan terendah

# # definisi nilai/tipe data list
# nilai = [56,78,45,67,78,66,67,93,89,79,69]

# # menghitung/menjumblahkan data
# totalNilai = sum(nilai)

# # menghitung siswa/index
# totalSiswa = len(nilai)

# ratarataNilai = totalNilai / totalSiswa

# # menhitung nilai tertinggi dan terendah
# nilaiTertinggi = max(nilai)
# nilaiTerendah = min(nilai)

# print("Total Nilai Siswa Adalah :", totalNilai)
# print("Total Siswa Adalah :", totalSiswa)
# print("Rata Rata Nilai Siswa :", ratarataNilai)
# print("Nilai Tertinggi Adalah :", nilaiTertinggi)
# print("Nilai Terendah Adalah :", nilaiTerendah)

    # menggunakan tipe data dict
# biodata = {
#     "nama" : "Mohammad Alfin Aldy Yansyah",
#     "umur" : 16,
#     "profesi" : "Pelajar"
# }

# print("Nama Kamu Adalah :", biodata["nama"])
# print("Umur Kamu Adalah :", biodata["umur"])
# print("Profesi Kamu Adalah :", biodata["profesi"])

    # menggunakan tipe data set
klub_a = {"Alfin", "Sholeh", "Sakti"}
klub_b = {"Daffa", "Ari", "Sakti"}
# menampilkan gabunagn anggota 2 klub
# gabungan = klub_a.union(klub_b)
# print("Gabungan anggota 2 klub tersebut adalah", gabungan)

# menampilkan anggota klub yang ada di kedua klub
anggota_bersama = klub_a.intersection(klub_b)
print("Anggota Bersama Klub A dan B Adalah :", anggota_bersama)


# seminar tik
numbers = [10, 20, 30, 40, 50, 60, 70]
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::2])
print(numbers[::-1])