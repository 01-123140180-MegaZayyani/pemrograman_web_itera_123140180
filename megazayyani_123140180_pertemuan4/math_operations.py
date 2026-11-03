# modul matematika python dan program penggunaannya
import math

def hitung_luas_persegi(sisi):
    """Menghitung luas persegi"""
    return sisi ** 2

def hitung_luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang"""
    return panjang * lebar

def hitung_luas_lingkaran(jari_jari):
    """Menghitung luas lingkaran"""
    PI = 3.14159
    return PI * (jari_jari ** 2)

def hitung_keliling_persegi(sisi):
    """Menghitung keliling persegi"""
    return 4 * sisi

def hitung_keliling_persegi_panjang(panjang, lebar):
    """Menghitung keliling persegi panjang"""
    return 2 * (panjang + lebar)

def hitung_keliling_lingkaran(jari_jari):
    """Menghitung keliling lingkaran"""
    return 2 * math.pi * jari_jari

def celsius_to_fahrenheit(celsius):
    """Mengkonversi celsius ke fahrenheit"""
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    """Mengkonversi celsius ke kelvin"""
    return celsius + 273.15
