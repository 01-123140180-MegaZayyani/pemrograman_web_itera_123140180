# ==============================================================================
# main.py
# Skrip eksekusi untuk menguji seluruh fungsionalitas sistem perpustakaan
# (tambah item, katalog, pencarian, peminjaman, pengembalian & denda).
# ==============================================================================

import sys
from datetime import date, timedelta

from library import Library
from library_item import Book, LibraryItem, Magazine, format_rupiah
from member import Member

LEBAR = 88


class Tema:
    AKTIF = False
    RESET = ""
    TEBAL = ""

    @staticmethod
    def warnai(teks: str, fg=None, bg=None, tebal: bool = False) -> str:
        return teks


# ------------------------------------------------------------------------------
# FUNGSI TAMPILAN
# ------------------------------------------------------------------------------
def cetak_banner():
    baris = ["", "SISTEM MANAJEMEN PERPUSTAKAAN",
             "Praktikum PAW Pertemuan 5: Python OOP", ""]
    for teks in baris:
        print(teks.center(LEBAR))
    print()


def cetak_bagian(judul: str):
    print()
    print(f"▌ {judul}")
    print("─" * LEBAR)


def cetak_hasil(hasil: tuple):
    """Menampilkan tuple (berhasil, pesan) tanpa warna."""
    berhasil, pesan = hasil
    lencana = "[ OK ]" if berhasil else "[GAGAL]"
    print(f"{lencana} {pesan}")


def cetak_info(teks: str):
    print(f"• {teks}")


def warnai_detail(teks: str) -> str:
    """Menyederhanakan detail katalog tanpa format warna."""
    hasil = []
    for baris in teks.split("\n"):
        if baris.startswith("#"):
            hasil.append(baris)
        elif ":" in baris:
            hasil.append(f"  {baris}")
        else:
            hasil.append(baris)
    return "\n".join(hasil)


def cetak_katalog(perpus: Library, hanya_tersedia: bool = True):
    jumlah = perpus.tampilkan_katalog(
        hanya_tersedia=hanya_tersedia,
        pencetak=lambda teks: print(warnai_detail(teks)),
    )
    label = "tersedia" if hanya_tersedia else "seluruh koleksi"
    cetak_info(f"Total {jumlah} item ({label}).")


# ------------------------------------------------------------------------------
# PROGRAM UTAMA
# ------------------------------------------------------------------------------
def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # agar simbol tampil di Windows
    except (AttributeError, ValueError):
        pass

    cetak_banner()
    hari_ini = date.today()

    # 1. ABSTRACT CLASS: tidak boleh diinstansiasi langsung 
    cetak_bagian("1. Enforcement Abstract Class")
    try:
        LibraryItem("X-000", "Item Gaib", 2020)
    except TypeError as err:
        cetak_info(f"Python menolak instansiasi langsung: {err}")

    # 2. MENAMBAHKAN ITEM 
    cetak_bagian("2. Menambahkan Item ke Perpustakaan")
    perpus = Library("Perpustakaan Teknik Informatika ITERA")
    daftar_item = [
        Book("BK-001", "Dasar Pemrograman Python", 2021, "Ahmad Fadhil", 320, "978-602-0001-01-1"),
        Book("BK-002", "Struktur Data dan Algoritma", 2020, "Nabila Putri", 450, "978-602-0001-02-8"),
        Book("BK-003", "Basis Data Modern", 2022, "Siti Rahma", 280),
        Magazine("MG-001", "Majalah Teknologi Nusantara", 2026, "Penerbit Nusantara", "Vol. 12 No. 3"),
        Magazine("MG-002", "Gadget dan Inovasi", 2026, "Inovasi Media", "Vol. 8 No. 11"),
    ]
    for item in daftar_item:
        cetak_hasil(perpus.tambah_item(item))
    cetak_hasil(perpus.tambah_item(daftar_item[0]))  # ID duplikat -> gagal
    cetak_info(str(perpus))

    # 3. MENAMPILKAN KATALOG 
    cetak_bagian("3. Menampilkan Daftar Item yang Tersedia")
    cetak_katalog(perpus)

    # 4. PENCARIAN 
    cetak_bagian("4. Mencari Item Berdasarkan ID atau Judul")
    for kata_kunci in ["bk-002", "python", "majalah", "tidak-ada"]:
        hasil = perpus.cari(kata_kunci)
        cetak_info(f"Cari '{kata_kunci}' -> {len(hasil)} hasil")
        for item in hasil:
            print(f"    {item}")  # memakai __str__

    # 5. POLYMORPHISM 
    cetak_bagian("5. Polymorphism: Satu Pemanggilan, Perilaku Berbeda")
    for item in perpus:
        denda_5 = format_rupiah(item.hitung_denda(5))
        denda_60 = format_rupiah(item.hitung_denda(60))
        print(f"  {item.item_id:<7}{item.jenis:<9}masa {item.masa_pinjam_hari:>2} hari | "
              f"terlambat 5 hari: {denda_5:<10}| 60 hari: {denda_60}")

    # 6. PEMINJAMAN & STATUS KETERSEDIAAN 
    cetak_bagian("6. Peminjaman & Status Ketersediaan")
    andi = Member("M-001", "Andi")
    sari = Member("M-002", "Sari")
    # Tanggal pinjam dimundurkan agar denda keterlambatan dapat didemonstrasikan
    cetak_hasil(perpus.pinjam_item("BK-001", andi, hari_ini - timedelta(days=20)))
    cetak_hasil(perpus.pinjam_item("MG-001", andi, hari_ini - timedelta(days=10)))
    cetak_hasil(perpus.pinjam_item("BK-003", andi, hari_ini))
    cetak_hasil(perpus.pinjam_item("MG-002", andi, hari_ini))   # melebihi batas 3 item
    cetak_hasil(perpus.pinjam_item("BK-001", sari))             # sedang dipinjam Andi
    cetak_hasil(perpus.pinjam_item("BK-002", sari))
    cetak_hasil(perpus.pinjam_item("ZZ-999", sari))             # ID tidak ada
    print()
    cetak_info(str(andi))
    cetak_info(str(sari))

    print()
    cetak_info("Katalog item yang masih TERSEDIA:")
    cetak_katalog(perpus, hanya_tersedia=True)
    print()
    cetak_info("Seluruh koleksi beserta status peminjaman:")
    cetak_katalog(perpus, hanya_tersedia=False)

    # 7. PENGEMBALIAN & DENDA 
    cetak_bagian("7. Pengembalian & Perhitungan Denda")
    cetak_hasil(perpus.kembalikan_item("BK-001", andi))   # terlambat 6 hari -> Rp 6.000
    cetak_hasil(perpus.kembalikan_item("MG-001", andi))   # terlambat 3 hari -> Rp 6.000
    cetak_hasil(perpus.kembalikan_item("BK-003", andi))   # tepat waktu
    cetak_hasil(perpus.kembalikan_item("BK-003", andi))   # sudah dikembalikan -> gagal
    print()
    cetak_info(str(andi))
    stat = perpus.statistik
    cetak_info(f"Statistik: total {stat['total']} | tersedia {stat['tersedia']} | "
               f"dipinjam {stat['dipinjam']} | per jenis {stat['per_jenis']}")

    # 8. ENCAPSULATION 
    cetak_bagian("8. Encapsulation & Property")
    buku = perpus.cari_berdasarkan_id("BK-001")
    cetak_info(f"Judul via property           : {buku.judul}")
    cetak_info(f"len(buku) -> jumlah halaman  : {len(buku)}")
    try:
        buku.item_id = "BK-999"  # property read-only
    except AttributeError as err:
        cetak_info(f"Ubah item_id ditolak          : {err}")
    try:
        buku.judul = "   "  # setter memvalidasi
    except ValueError as err:
        cetak_info(f"Setter judul menolak nilai   : {err}")
    try:
        print(buku.__jumlah_halaman)  # private -> AttributeError
    except AttributeError:
        cetak_info("Akses langsung buku.__jumlah_halaman GAGAL (AttributeError).")
    cetak_info(f"Via name mangling            : {buku._Book__jumlah_halaman} halaman")

    # 9. INSPEKSI PEWARISAN 
    cetak_bagian("9. Inspeksi Pewarisan (isinstance, issubclass, MRO)")
    majalah = perpus.cari_berdasarkan_id("MG-001")
    cetak_info(f"isinstance(buku, LibraryItem)      : {isinstance(buku, LibraryItem)}")
    cetak_info(f"isinstance(majalah, Book)          : {isinstance(majalah, Book)}")
    cetak_info(f"issubclass(Magazine, LibraryItem)  : {issubclass(Magazine, LibraryItem)}")
    cetak_info(f"MRO Book                           : {[c.__name__ for c in Book.__mro__]}")
    cetak_info(f"repr(majalah)                      : {majalah!r}")
    cetak_info(f"Total objek LibraryItem dibuat     : {LibraryItem.total_item_dibuat}")
    cetak_info(f"Total objek Member dibuat          : {Member.total_anggota}")
    print()


if __name__ == "__main__":
    main()