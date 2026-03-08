todo_list = []
while True:
    print('''
    === Automated To-Do List ===
    1. Tambahkan Tugas
    2. Lihat Tugas
    3. Hapus Tugas
    4. Keluar
    ''')
    choice = int(input("Pilih menu (1/2/3/4) : "))

    if choice == 1:
        task = input("Tambahkan Tugas : ")
        todo_list.append(task)
        print(f"Tugas '{task}' Berhasil Ditambahkan")
    elif choice == 2:
        if not todo_list:
            print("Tidak Ada Tugas...")
        else:
            print("Ini Tugasmu")
            for index, task in enumerate(todo_list, start=1):
                print(f"{index}. {task}")
    elif choice == 3:
        if not todo_list:
            print("Tidak Ada Yang Perlu Dihapus")
        else:
            task_number = int(input("Pilih Tugas Yang Perlu Dihapus")) - 1
            if 0 <= task_number < len(todo_list):
                removed_task = todo_list.pop(task_number)
                print(f"Tugas '{removed_task}' Berhasil Dihapus")
            else:
                print("Nomor Yang Anda Pilih Tidak Valid")
    elif choice == 4:
        print("Terimakasih Sudah Menggunakan Program Saya")
        break
    else:
        print("Pilihan Tidak Valid")