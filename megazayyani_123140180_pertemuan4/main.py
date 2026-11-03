# program utama untuk file main.py

import math_operations as mo
from math_operations import celsius_to_fahrenheit, celsius_to_kelvin


def tampilkan_hasil(judul, hasil):
    """Menampilkan daftar kalkulasi dalam tabel.

    Args:
        judul: Judul bagian yang ditampilkan.
        hasil: Daftar tuple berisi nama operasi, input, dan hasil kalkulasi.

    Returns:
        None.
    """
    print(f"\n{judul}")
    print(f"{'Operasi':<32} {'Input':<24} {'Hasil':>12}")
    print("-" * 70)
    for operasi, nilai_input, hasil_kalkulasi in hasil:
        print(f"{operasi:<32} {nilai_input:<24} {hasil_kalkulasi:>12.2f}")


def main():
    print("Penggunaan seluruh fungsi dari file Math Operations")

    tampilkan_hasil("Luas Bangun Datar", [
        ("Luas persegi", "sisi=4", mo.hitung_luas_persegi(4)),
        ("Luas persegi", "sisi=7", mo.hitung_luas_persegi(7)),
        ("Luas persegi panjang", "panjang=5, lebar=3",
         mo.hitung_luas_persegi_panjang(5, 3)),
        ("Luas persegi panjang", "panjang=8, lebar=2",
         mo.hitung_luas_persegi_panjang(8, 2)),
        ("Luas lingkaran", "jari-jari=3", mo.hitung_luas_lingkaran(3)),
        ("Luas lingkaran", "jari-jari=5", mo.hitung_luas_lingkaran(5)),
    ])

    tampilkan_hasil("Keliling Bangun Datar", [
        ("Keliling persegi", "sisi=4", mo.hitung_keliling_persegi(4)),
        ("Keliling persegi", "sisi=7", mo.hitung_keliling_persegi(7)),
        ("Keliling persegi panjang", "panjang=5, lebar=3",
         mo.hitung_keliling_persegi_panjang(5, 3)),
        ("Keliling persegi panjang", "panjang=8, lebar=2",
         mo.hitung_keliling_persegi_panjang(8, 2)),
        ("Keliling lingkaran", "jari-jari=3",
         mo.hitung_keliling_lingkaran(3)),
        ("Keliling lingkaran", "jari-jari=5",
         mo.hitung_keliling_lingkaran(5)),
    ])

    tampilkan_hasil("Konversi Suhu", [
        ("Celsius ke Fahrenheit", "celsius=0",
         celsius_to_fahrenheit(0)),
        ("Celsius ke Fahrenheit", "celsius=25",
         celsius_to_fahrenheit(25)),
        ("Celsius ke Fahrenheit", "celsius=-10",
         celsius_to_fahrenheit(-10)),
        ("Celsius ke Kelvin", "celsius=0", celsius_to_kelvin(0)),
        ("Celsius ke Kelvin", "celsius=25", celsius_to_kelvin(25)),
        ("Celsius ke Kelvin", "celsius=-10", celsius_to_kelvin(-10)),
    ])


if __name__ == "__main__":
    main()
