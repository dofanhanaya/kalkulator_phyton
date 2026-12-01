"""Operasi pembagian."""


def bagi(a, b):
    """Mengembalikan hasil a / b. Memunculkan ZeroDivisionError jika b = 0."""
    if b == 0:
        raise ZeroDivisionError("Tidak bisa dibagi nol")
    return a / b


DAFTAR_OPERASI = {
    "4": ("Pembagian", bagi),
}
