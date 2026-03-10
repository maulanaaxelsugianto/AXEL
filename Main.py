username_benar = "jus"
password_benar = "jus99"

data_jus = []

# LOGIN
def login():
    print("=== LOGIN SISTEM ===")
    while True:
        user = input("Username: ")
        pw = input("Password: ")

        if user == username_benar and pw == password_benar:
            print("Login berhasil!")
            break
        else:
            print("Username atau password salah!")

# TAMBAH DATA
def tambah_jus():
    nama = input("Nama Jus: ")
    harga = input("Harga Jus: ")

    jus = {
        "nama": nama,
        "harga": harga
    }

    data_jus.append(jus)
    print("Jus berhasil ditambahkan!")

# LIHAT DATA
def lihat_jus():
    if len(data_jus) == 0:
        print("Belum ada data jus.")
    else:
        print("\n=== DAFTAR JUS ===")
        for i, s in enumerate(data_jus,start=1):
            print(f"{i}. {s['nama']} - Rp{s['harga']}")

# EDIT DATA
def edit_jus():
    lihat_jus()
    if len(data_jus) > 0:
        nomor = int(input("Pilih nomor jus: ")) - 1
        if nomor < len(data_jus):
            nama = input("Nama jus baru: ")
            harga = input("Harga baru: ")

            data_jus[nomor]["nama"] = nama
            data_jus[nomor]["harga"] = harga
            print("Data berhasil diupdate!")

# HAPUS DATA
def hapus_jus():
    lihat_jus()
    if len(data_jus) > 0:
        nomor = int(input("Pilih nomor yang dihapus: ")) - 1

        if nomor < len(data_jus):
            data_jus.pop(nomor)
            print("Data berhasil dihapus!")

# MENU
def menu():
    while True:
        print("\n===== MENU =====")
        print("1. Tambah jus")
        print("2. Lihat jus")
        print("3. Edit jus")
        print("4. Hapus jus")
        print("5 Keluar")

        pilih = input("Pilih menu:")
        if pilih == "1":
            tambah_jus()
        elif pilih == "2":
            lihat_jus()
        elif pilih == "3":
            edit_jus()
        elif pilih == "4":
            hapus_jus()
        elif pilih =="5":
            print("Program selesai.")
            break
        else:
            print("Menu tidak tersedia!")

# PROGRAM UTAMA
login()
menu()