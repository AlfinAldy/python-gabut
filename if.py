age = int(input("Masukkan Umur Anda : "))
nilai = int(input("Masukkan Nilai anda : "))
wajah = input("Masukkan Ciri2 wajah anda : ")

if age >= 18:
    if nilai >= 60:
        print("Kamu Lulus")
        if wajah == "Tampan":
            print("Perfect!!!!!!!!")
    else:
        print("Nilai Anda Kurang")
else:
    print("Umur Anda teralalu muda")