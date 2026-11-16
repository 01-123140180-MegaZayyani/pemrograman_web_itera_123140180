# Praktikum PAW Pertemuan 5: Python OOP
## Sistem Manajemen Perpustakaan Sederhana

---

## 1. Identitas Mahasiswa

| Keterangan | Isi |
|---|---|
| **Nama Lengkap** | Mega Zayyani |
| **NIM** | 123140180 |
| **Kelas Praktikum** |  RB |

---

## 2. Deskripsi Program

Program ini adalah sistem manajemen perpustakaan berbasis terminal. Pengguna (lewat `main.py`) dapat
**menambahkan item**, **menampilkan daftar item yang tersedia**, **mencari item berdasarkan judul atau ID**,
serta mendemonstrasikan **peminjaman, status ketersediaan, pengembalian, dan denda keterlambatan**.

### Alur Program

1. `main.py` membuat objek `Library`, lalu menambahkan beberapa `Book` dan `Magazine`.
2. Katalog ditampilkan, lalu item dicari berdasarkan ID atau judul.
3. Objek `Member` meminjam item. Status item berubah menjadi *Dipinjam* dan jatuh tempo dihitung otomatis
   sesuai jenis item (buku 14 hari, majalah 7 hari).
4. Saat dikembalikan, denda dihitung oleh `hitung_denda()` milik masing-masing jenis item.

### Penerapan 4 Pilar OOP

| Pilar | Penerapan di program |
|---|---|
| **Class & Object** | `LibraryItem`, `Book`, `Magazine`, `Member`, `Library`. Atribut class (`total_item_dibuat`, `MAKS_PINJAMAN`), atribut instance, serta dunder `__str__`, `__repr__`, `__len__`, `__eq__`, `__iter__`. |
| **Inheritance** | `Book` dan `Magazine` mewarisi `LibraryItem`; constructor parent dipanggil lewat `super().__init__()`; method helper `_detail_dasar()` dipakai ulang oleh subclass (prinsip DRY). |
| **Encapsulation** | Atribut *private* (`__item_id`, `__dipinjam`, `__jatuh_tempo`, `__jumlah_halaman`, `__koleksi`, `__item_dipinjam`), atribut *protected* (`_judul`, `_penulis`, `_total_denda`), dan `@property` + `@setter` dengan validasi (`judul`, `jumlah_halaman`, `edisi`). |
| **Polymorphism** | `hitung_denda()`, `get_detail()`, `jenis`, dan `masa_pinjam_hari` berperilaku berbeda di `Book` dan `Magazine`. `Library` dan `main.py` memanggilnya seragam tanpa `if-elif` per jenis. |
| **Abstraction** | `LibraryItem(ABC)` memuat 2 `@abstractmethod` dan 2 abstract property sebagai kontrak; instansiasi langsung ditolak dengan `TypeError`. |

---

## 3. Struktur Folder

```
megazayyani_123140180_pertemuan5/
├── latihan/
│   ├── 01_everything_is_object.py
│   ├── 01_procedural_vs_oop.py
│   ├── 02_class_object.py
│   ├── 03_inheritance.py
│   ├── 04_encapsulation.py
│   ├── 05_polymorphism.py
│   └── 06_abstract_class.py
├── tugas_perpustakaan/
│   ├── library_item.py   # abstract class LibraryItem + Book + Magazine
│   ├── member.py         # class Member
│   ├── library.py        # class Library (koleksi private __koleksi)
│   └── main.py           # skrip uji seluruh fitur
├── screenshots/          # bukti tangkapan layar output
├── README.md
└── .gitignore
```

---

## 4. Panduan Menjalankan Program

Prasyarat: **Python 3.10+** (tanpa library tambahan).

```bash
# 1. Masuk ke folder tugas
cd megazayyani_123140180_pertemuan5/tugas_perpustakaan

# 2. Cek versi Python
python --version

# 3. Jalankan program
python main.py
```


## 5. Screenshot Output

**a. Penambahan item**

![Screenshot penambahan item](screenshots/01_tambah_item.png)

**b. Pencarian item (berdasarkan ID dan judul)**

![Screenshot pencarian item](screenshots/02_pencarian.png)

**c. Penampilan katalog item tersedia**

![Screenshot katalog](screenshots/03_katalog.png)

**d. (Tambahan) Peminjaman, pengembalian, dan denda**

![Screenshot peminjaman dan denda](screenshots/04_pinjam_denda.png)
![Screenshot peminjaman dan denda2](screenshots/04_pinjam_denda2.png)

---

## 6. Catatan

- Setiap class dan method penting dilengkapi docstring/komentar sebagai dokumentasi kode.
- Direktori `__pycache__/` dan `venv/` tidak diunggah (lihat `.gitignore`).