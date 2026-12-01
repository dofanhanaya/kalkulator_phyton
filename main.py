"""Kalkulator sederhana berbasis terminal."""

import operasi_dasar
import operasi_lanjut


def gabung_operasi():
    """Menggabungkan daftar operasi dari semua modul."""
    daftar_operasi = {}
    daftar_operasi.update(operasi_dasar.DAFTAR_OPERASI)
    daftar_operasi.update(operasi_lanjut.DAFTAR_OPERASI)
    return daftar_operasi


def baca_angka(pesan):
    """Meminta angka dari pengguna sampai masukannya valid."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Masukan harus berupa angka.")


def main():
    """Menampilkan menu, membaca masukan, lalu mencetak hasil."""
    daftar_operasi = gabung_operasi()

    print("=== KALKULATOR ===")
    for kode, (nama, _) in daftar_operasi.items():
        print(f"{kode}. {nama}")

    pilihan = input("Pilih operasi: ")
    if pilihan not in daftar_operasi:
        print("Pilihan tidak valid.")
        return

    angka_pertama = baca_angka("Angka pertama: ")
    angka_kedua = baca_angka("Angka kedua: ")
    nama, fungsi = daftar_operasi[pilihan]

    try:
        print(f"Hasil {nama}: {fungsi(angka_pertama, angka_kedua)}")
    except ZeroDivisionError:
        print("Error: tidak bisa membagi dengan nol.")


if __name__ == "__main__":
    main()
