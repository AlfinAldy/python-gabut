age = int(input("Masukkan Umur Anda : "))
hasId = input("Kamu Punya KTP? (YES/No) : ").lower()

if age >= 18 and hasId == "yes":
  print("Kamu Boleh Menikah")
else:
  print("Kamu Belum Boleh Menikah")