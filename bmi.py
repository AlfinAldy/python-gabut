berat = float(input("Masukkan Berat Badan Anda : "))
tinggi = float(input("Masukkan Tinggi Badan Anda : "))
bmi = berat /(tinggi ** 2)

if bmi < 18.5:
    category = "Kurus Njirr"
elif 18.5 <= bmi < 25:
    category = "Normal nihhh"
elif 25 <= bmi < 30:
    category = "Wanjir Gendut"
else: 
    category = "Obesitas"
print(f"BMI Anda Adalah : {bmi}")
print(f"Anda Termasuk : {category}")