# ==============================================================================
# library.py
# Class Library untuk menyimpan & mengelola koleksi item perpustakaan
# ==============================================================================

from library_item import LibraryItem
from member import Member


class Library:
    """
    Pengelola koleksi perpustakaan.

    Koleksi disimpan pada atribut PRIVATE __koleksi sehingga hanya bisa diubah
    lewat method resmi (tambah_item), bukan dimanipulasi langsung dari luar.
    """

    def __init__(self, nama: str):
        self.nama = nama
        self.__koleksi = []  # PRIVATE: list berisi objek LibraryItem

    # ---------------------------- MENAMBAH ITEM -------------------------------
    def tambah_item(self, item: LibraryItem) -> tuple:
        """Menambah item. Menerima Book/Magazine/subclass apa pun dari LibraryItem."""
        if not isinstance(item, LibraryItem):
            raise TypeError("Hanya objek turunan LibraryItem yang boleh ditambahkan!")
        if item in self.__koleksi:  # memakai __eq__ (bandingkan ID)
            return False, f"Item dengan ID {item.item_id} sudah terdaftar."
        self.__koleksi.append(item)
        return True, f"{item.jenis} '{item.judul}' ({item.item_id}) ditambahkan ke koleksi."

    # ---------------------------- MENAMPILKAN ---------------------------------
    @property
    def daftar_tersedia(self) -> list:
        """Daftar item yang TIDAK sedang dipinjam."""
        return [item for item in self.__koleksi if not item.is_dipinjam]

    def tampilkan_katalog(self, hanya_tersedia: bool = True, pencetak=print) -> int:
        """
        Menampilkan katalog. Parameter `pencetak` adalah fungsi pencetak teks
        (default print) sehingga tampilan bisa diwarnai oleh main.py tanpa
        mengubah logika di sini.

        Polimorfisme: cukup memanggil item.get_detail() tanpa if-elif per jenis.
        """
        daftar = self.daftar_tersedia if hanya_tersedia else list(self.__koleksi)
        if not daftar:
            pencetak("(Tidak ada item untuk ditampilkan)")
            return 0
        for nomor, item in enumerate(daftar, start=1):
            pencetak(f"#{nomor}\n{item.get_detail()}\n")
        return len(daftar)

    # ---------------------------- MENCARI -------------------------------------
    def cari_berdasarkan_id(self, item_id: str):
        """Mencari satu item berdasarkan ID (tidak peka huruf besar/kecil)."""
        kunci = item_id.strip().upper()
        for item in self.__koleksi:
            if item.item_id == kunci:
                return item
        return None

    def cari_berdasarkan_judul(self, kata_kunci: str) -> list:
        """Mencari item yang judulnya mengandung kata kunci (substring)."""
        kunci = kata_kunci.strip().lower()
        if not kunci:
            return []
        return [item for item in self.__koleksi if kunci in item.judul.lower()]

    def cari(self, kata_kunci: str) -> list:
        """Pencarian gabungan: ID dahulu, lalu judul (tanpa duplikat)."""
        hasil = []
        item_id = self.cari_berdasarkan_id(kata_kunci)
        if item_id is not None:
            hasil.append(item_id)
        for item in self.cari_berdasarkan_judul(kata_kunci):
            if item not in hasil:
                hasil.append(item)
        return hasil

    # ---------------------------- PEMINJAMAN ----------------------------------
    def pinjam_item(self, item_id: str, anggota: Member, tanggal_pinjam=None) -> tuple:
        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            return False, f"Item dengan ID '{item_id}' tidak ditemukan."
        return anggota.pinjam(item, tanggal_pinjam)

    def kembalikan_item(self, item_id: str, anggota: Member, tanggal_kembali=None) -> tuple:
        item = self.cari_berdasarkan_id(item_id)
        if item is None:
            return False, f"Item dengan ID '{item_id}' tidak ditemukan."
        return anggota.kembalikan(item, tanggal_kembali)

    # ---------------------------- STATISTIK -----------------------------------
    @property
    def statistik(self) -> dict:
        total = len(self.__koleksi)
        dipinjam = sum(1 for item in self.__koleksi if item.is_dipinjam)
        per_jenis = {}
        for item in self.__koleksi:
            per_jenis[item.jenis] = per_jenis.get(item.jenis, 0) + 1
        return {"total": total, "tersedia": total - dipinjam,
                "dipinjam": dipinjam, "per_jenis": per_jenis}

    # ---------------------------- DUNDER --------------------------------------
    def __len__(self) -> int:
        return len(self.__koleksi)

    def __iter__(self):
        """Iterasi aman: memakai salinan agar koleksi asli tidak berubah saat di-loop."""
        return iter(list(self.__koleksi))

    def __str__(self) -> str:
        return f"Library '{self.nama}' - {len(self.__koleksi)} item"