def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagi tidak boleh nol.")
    return a / b


def modulus(a, b):
    if b == 0:
        raise ValueError("Pembagi modulus tidak boleh nol.")
    return a % b


OPERASI = {
    "1": ("+", tambah),
    "2": ("-", kurang),
    "3": ("x", kali),
    "4": (":", bagi),
    "5": ("%", modulus),
}


def baca_bilangan(label):
    while True:
        try:
            return float(input(label))
        except ValueError:
            print("Input harus berupa angka (contoh: 12 atau 3.5). Coba lagi.")


def tampilkan_menu():
    print("\n=== KALKULATOR INTERAKTIF V1.0 - PRAKTIKUM GIT ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Modulus")
    print("0. Keluar")


def main():
    riwayat = []
    while True:
        tampilkan_menu()
        pilihan = input("Pilih operasi: ").strip()
        if pilihan == "0":
            print("\nRiwayat perhitungan:")
            if riwayat:
                print("\n".join(riwayat))
            else:
                print("(kosong)")
            print("Sampai jumpa!")
            return
        if pilihan not in OPERASI:
            print("Pilihan tidak dikenal.")
            continue

        a = baca_bilangan("Bilangan pertama: ")
        b = baca_bilangan("Bilangan kedua: ")
        simbol, fungsi = OPERASI[pilihan]
        try:
            hasil = fungsi(a, b)
            catatan = f"{a:g} {simbol} {b:g} = {hasil:g}"
            riwayat.append(catatan)
            print(catatan)
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
