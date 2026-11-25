# Tugas Praktikum Pertemuan 6 RESTful API Pyramid (Mahasiswa & Matakuliah)

## Identitas Praktikan

| | |
|---|---|
| Nama Lengkap | Mega Zayyani |
| NIM | 123140180 |
| Kelas Praktikum | RB |

## Deskripsi Aplikasi

Aplikasi RESTful API berbasis **Pyramid Framework**, **SQLAlchemy ORM**, **Alembic**, dan
**PostgreSQL**. Menyediakan operasi CRUD untuk dua modul:

- **Mahasiswa** (`/api/mahasiswa`)
- **Matakuliah** (`/api/matakuliah`) dengan atribut `kode_mk`, `nama_mk`, `sks`, `semester`

Validasi pada modul Matakuliah: field wajib lengkap, `kode_mk` unik, serta `sks` dan
`semester` harus bilangan bulat lebih dari 0. [TAMBAHKAN/UBAH SESUAI KEBUTUHAN]

## Prasyarat

- Python [VERSI]
- PostgreSQL [VERSI]
- Git

## Instalasi dan Menjalankan

1. Clone repositori dan masuk ke folder tugas:

   ```bash
   git clone https://github.com/01-123140180-MegaZayyani/pemrograman_web_itera_123140180
   cd pemrograman_web_itera_megazayyani_123140180_pertemuan6
   ```

2. Buat dan aktifkan virtual environment:

   ```bash
   python -m venv venv
   venv\Scripts\activate.bat          # Windows CMD
   # venv\Scripts\Activate.ps1        # Windows PowerShell
   # source venv/bin/activate         # macOS / Linux
   ```

3. Pasang dependensi:

   ```bash
   pip install --upgrade pip setuptools
   pip install -e ".[testing]"
   pip install psycopg2-binary
   ```

4. Siapkan database PostgreSQL (jalankan di `psql -U postgres`):

   ```sql
   CREATE DATABASE pyramid_mahasiswa;
   CREATE USER pyramid_user WITH ENCRYPTED PASSWORD pyramid_pass;
   GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
   \c pyramid_mahasiswa
   GRANT ALL ON SCHEMA public TO pyramid_user;
   ```

5. Sesuaikan `sqlalchemy.url` di `development.ini` (host: localhost, port: [PORT POSTGRESQL]).

6. Jalankan migrasi dan seeding data awal:

   ```bash
   alembic -c development.ini upgrade head
   python -m pyramid_mahasiswa.scripts.initialize_db development.ini
   ```

7. Jalankan server:

   ```bash
   pserve development.ini --reload
   ```

   Server berjalan di `http://localhost:6543`.

## Daftar Endpoint

| Method | URL | Keterangan | Status |
|---|---|---|---|
| GET | /api/mahasiswa | Daftar mahasiswa | 200 |
| GET | /api/mahasiswa/{id} | Detail mahasiswa | 200, 404 |
| POST | /api/mahasiswa | Tambah mahasiswa | 200, 400 |
| PUT | /api/mahasiswa/{id} | Ubah mahasiswa | 200, 400, 404 |
| DELETE | /api/mahasiswa/{id} | Hapus mahasiswa | 200, 404 |
| GET | /api/matakuliah | Daftar mata kuliah | 200 |
| GET | /api/matakuliah/{id} | Detail mata kuliah | 200, 404 |
| POST | /api/matakuliah | Tambah mata kuliah | 200, 400 |
| PUT | /api/matakuliah/{id} | Ubah mata kuliah | 200, 400, 404 |
| DELETE | /api/matakuliah/{id} | Hapus mata kuliah | 200, 404 |

## Bukti Pengujian (Screenshot)

Simpan semua screenshot di folder `screenshots/`.

### Mahasiswa

| Skenario | Screenshot |
|---|---|
| READ ALL | ![](screenshots/mhs_read_all.png) |
| READ ONE | ![](screenshots/mhs_read_one.png) |
| CREATE | ![](screenshots/mhs_create.png) |
| UPDATE | ![](screenshots/mhs_update.png) |
| DELETE | ![](screenshots/mhs_delete.png) |
| 404 Not Found | ![](screenshots/mhs_404.png) |

### Matakuliah

| Skenario | Screenshot |
|---|---|
| READ ALL | ![](screenshots/mk_read_all.png) |
| READ ONE | ![](screenshots/mk_read_one.png) |
| CREATE | ![](screenshots/mk_create.png) |
| UPDATE | ![](screenshots/mk_update.png) |
| DELETE | ![](screenshots/mk_delete.png) |
| 400 Bad Request (field wajib kosong) | ![](screenshots/mk_400_kosong.png) |
| 400 Bad Request (sks tidak valid) | ![](screenshots/mk_400_sks.png) |
| 404 Not Found | ![](screenshots/mk_404.png) |
| Data di PostgreSQL (`SELECT * FROM matakuliah;`) | ![](screenshots/mk_db.png) |

## Struktur Proyek

```
pyramid_mahasiswa/                        ← [B] root proyek
├── .gitignore                            [EDIT]  tambah venv/, __pycache__/
├── README.md                             [TIMPA] template tugas
├── development.ini                       [EDIT]  listen = 127.0.0.1:6543
├── screenshots/                          [BARU]
└── pyramid_mahasiswa/                    ← [C] package Python
    ├── routes.py                         [EDIT]  + 5 route matakuliah
    ├── alembic/versions/
    │   └── 20261125_9c1f4e7a2b3d.py      [BARU]  atau hasil --autogenerate
    ├── models/
    │   ├── __init__.py                   [EDIT]  + impor Matakuliah
    │   └── matakuliah.py                 [BARU]
    ├── scripts/
    │   └── initialize_db.py              [EDIT]  seeding mahasiswa + matakuliah
    └── views/
        └── matakuliah.py                 [BARU]
```

## Catatan

[OPSIONAL: kendala yang dihadapi dan keputusan desain, mis. duplikat kode_mk ditolak dengan 400]
