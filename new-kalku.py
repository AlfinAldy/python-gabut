import tkinter as tk

# Membuat window
root = tk.Tk()
root.title("Kalkulator Python")
root.geometry("300x400")

# Variabel untuk menyimpan input
expression = ""

# Fungsi menambah angka ke layar
def tekan(angka):
    global expression
    expression += str(angka)
    input_text.set(expression)

# Fungsi menghitung hasil
def hitung():
    global expression
    try:
        hasil = str(eval(expression))
        input_text.set(hasil)
        expression = hasil
    except:
        input_text.set("Error")
        expression = ""

# Fungsi clear
def clear():
    global expression
    expression = ""
    input_text.set("")

# Tampilan layar
input_text = tk.StringVar()

layar = tk.Entry(root, textvariable=input_text, font=("Arial",20), bd=10, insertwidth=2, width=14, borderwidth=4, justify="right")
layar.grid(row=0, column=0, columnspan=4)

# Tombol angka
tombol = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

for (text, row, col) in tombol:
    if text == "=":
        tk.Button(root, text=text, width=5, height=2, font=("Arial",14),
                  command=hitung).grid(row=row, column=col)
    else:
        tk.Button(root, text=text, width=5, height=2, font=("Arial",14),
                  command=lambda t=text: tekan(t)).grid(row=row, column=col)

# Tombol clear
tk.Button(root, text="C", width=22, height=2, font=("Arial",14),
          command=clear).grid(row=5, column=0, columnspan=4)

root.mainloop()