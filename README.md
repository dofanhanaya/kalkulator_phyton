# Kalkulator Python

## Pendahuluan
Program ini adalah kalkulator sederhana yang ditulis dengan Python.
Program dapat melakukan perhitungan dasar dan dibuat untuk tugas
mata kuliah CSP1071 Pengenalan Pemrograman.

## Fitur Utama
(isi di sini)

## Panduan Instalasi
(isi di sini)

## Panduan Menjalankan
1. Buka terminal di folder `kalkulator_phyton`.
2. Jalankan program dengan perintah:
   ```bash
   python main.py
   ```
3. Jika memakai Windows dan perintah di atas tidak berhasil, jalankan `py main.py`.
4. Ikuti petunjuk di layar: masukkan angka dan pilih operasi.

## Dokumentasi Teknis

### Struktur Berkas
| Berkas | Peran |
|---|---|
| `main.py` | Program utama, menerima masukan dan memanggil operasi |
| `operasi_tambah.py` | Fungsi penjumlahan |
| `operasi_pengurangan.py` | Fungsi pengurangan |
| `operasi_kali.py` | Fungsi perkalian |
| `operasi_pembagian.py` | Fungsi pembagian |

### Flowchart
```mermaid
flowchart TD
    A([Mulai]) --> B[/Masukkan angka pertama/]
    B --> C[/Masukkan angka kedua/]
    C --> D[/Pilih operasi/]
    D --> E{Operasi apa?}
    E -->|Tambah| F[Panggil operasi_tambah]
    E -->|Kurang| G[Panggil operasi_pengurangan]
    E -->|Kali| H[Panggil operasi_kali]
    E -->|Bagi| I{Angka kedua = 0?}
    I -->|Ya| J[/Tampilkan pesan error/]
    I -->|Tidak| K[Panggil operasi_pembagian]
    F --> L[/Tampilkan hasil/]
    G --> L
    H --> L
    K --> L
    J --> M([Selesai])
    L --> M
```

### Penjelasan
Program dimulai dari `main.py`. Pengguna memasukkan dua angka lalu memilih operasi. Berdasarkan pilihan itu, `main.py` memanggil fungsi dari berkas operasi yang sesuai. Pada pembagian, program memeriksa dulu apakah angka kedua sama dengan nol agar tidak terjadi error. Hasil perhitungan ditampilkan ke layar, lalu program selesai.

## Daftar Kontributor
(isi di sini)
