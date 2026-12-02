def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("x", kali),
}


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
        if pilihan not in OPERASI:
            print("Pilihan tidak dikenal.")
            continue

        a = float(input("Bilangan pertama: "))
        b = float(input("Bilangan kedua: "))
        simbol, fungsi = OPERASI[pilihan]
        hasil = fungsi(a, b)
        print(f"{a:g} {simbol} {b:g} = {hasil:g}")


if __name__ == "__main__":
    main()
