# Tugas Pemrograman Web - Pertemuan 4

## Identitas Mahasiswa

- **Nama:** Mega Zayyani
- **NIM:** 123140180

## Deskripsi Proyek

Proyek ini berisi tiga latihan program Python: menghitung BMI, mengolah nilai
mahasiswa, serta menggunakan modul operasi matematika. Program menampilkan
hasilnya langsung di terminal.

## Daftar Berkas

| Berkas | Kegunaan |
| --- | --- |
| `tugas1_bmi.py` | Meminta berat dan tinggi badan, menghitung BMI, lalu menampilkan kategorinya. |
| `tugas2_nilai_mahasiswa.py` | Menghitung nilai akhir dan grade mahasiswa, serta menampilkan nilai tertinggi dan terendah. |
| `math_operations.py` | Menyediakan fungsi luas, keliling, dan konversi suhu untuk digunakan sebagai modul. |
| `main.py` | Mengimpor dan menguji seluruh fungsi pada `math_operations.py` dengan beberapa nilai input. |

## Alur Kerja dan Fungsi Program

### Soal 1. Penghitung BMI

Program meminta berat badan dalam kilogram dan tinggi badan dalam meter.
Fungsi `hitung_bmi` menghitung BMI dengan rumus
`berat_kg / (tinggi_m ** 2)`. Fungsi `kategorikan_bmi` mengelompokkan hasil
menjadi Kurus, Normal, Berat badan berlebih, atau Obesitas. Tinggi yang
nilainya nol atau negatif ditolak.

### Soal 2. Nilai Mahasiswa

Program menggunakan data contoh mahasiswa yang sudah tercantum di dalam
berkas. Nilai akhir dihitung dengan bobot UTS 30%, UAS 40%, dan tugas 30%.
Fungsi `grade_nilai` menentukan grade A sampai E, sedangkan
`tampilkan_data_mahasiswa` menampilkan tabel nilai sekaligus nilai akhir
tertinggi dan terendah.

### Soal 3. Modul Operasi Matematika

`math_operations.py` menyediakan fungsi untuk menghitung luas dan keliling
persegi, persegi panjang, serta lingkaran, dan mengonversi Celsius ke
Fahrenheit atau Kelvin. `main.py` menggunakan dua bentuk impor:
`import math_operations as mo` dan `from math_operations import ...`.
Seluruh fungsi dipanggil dengan beberapa nilai uji dan hasilnya ditampilkan
dalam tabel per kategori.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang. Buka terminal di folder proyek ini:

```powershell
cd megazayyani_123140180_pertemuan4
```

Jalankan setiap program dengan perintah berikut:

```powershell
# Soal 1: masukkan berat (kg) dan tinggi (m) saat diminta
python tugas1_bmi.py
atau
py tugas1_bmi.py

# Soal 2: tampilkan pengolahan data mahasiswa contoh
python tugas2_nilai_mahasiswa.py
atau
py tugas2_nilai_mahasiswa.py

# Soal 3: jalankan pengujian seluruh operasi matematika
python main.py
atau
py main.py
```

`math_operations.py` adalah modul yang digunakan oleh `main.py`, bukan program
mandiri yang menampilkan hasil ketika dijalankan. Untuk mencoba modul secara
langsung dari terminal pada folder yang sama:

```powershell
python -c "import math_operations as mo; print(mo.hitung_luas_persegi(4))"
```

Program-program ini hanya menggunakan pustaka standar Python dan tidak
memerlukan instalasi paket tambahan.

## Bukti Eksekusi di Terminal

Tambahkan screenshot terminal yang menunjukkan hasil aktual setiap soal.
Simpan gambar di folder `screenshots/` menggunakan nama berikut, lalu isi
tautan gambar di bawah ini:

### Soal 1. BMI

![Hasil eksekusi program BMI](screenshots/soal1-bmi.png)

### Soal 2. Nilai mahasiswa

![Hasil eksekusi program nilai mahasiswa](screenshots/soal2-nilai-mahasiswa.png)

### Soal 3. Operasi matematika

![Hasil eksekusi program operasi matematika](screenshots/soal3-main_program.png)

## Konvensi Kode

Setiap fungsi memiliki docstring yang menjelaskan parameter dan nilai
kembaliannya. Kode menggunakan indentasi empat spasi dan penamaan
`snake_case` sesuai konvensi PEP 8.
