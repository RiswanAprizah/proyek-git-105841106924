def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            return
        if pilihan in ("1", "2", "3"):
            print("Operasi belum tersedia.")
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
