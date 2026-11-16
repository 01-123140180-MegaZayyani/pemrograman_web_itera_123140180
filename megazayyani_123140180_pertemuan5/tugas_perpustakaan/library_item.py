# ==============================================================================
# library_item.py
# Abstract class LibraryItem beserta subclass Book dan Magazine
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import date, timedelta


def format_rupiah(nilai: float) -> str:
    """Mengubah angka menjadi format Rupiah, contoh: 6000 -> 'Rp 6.000'."""
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")


# ------------------------------------------------------------------------------
# 1. ABSTRACT BASE CLASS
# ------------------------------------------------------------------------------
class LibraryItem(ABC):
    """
    Kontrak dasar untuk SEMUA item perpustakaan (buku, majalah, dst).

    Class ini abstract sehingga tidak dapat diinstansiasi langsung. Subclass
    wajib mengimplementasikan: jenis, masa_pinjam_hari, hitung_denda(), get_detail().
    """

    # ATRIBUT CLASS: dibagi bersama seluruh instance
    total_item_dibuat = 0

    def __init__(self, item_id: str, judul: str, tahun_terbit: int):
        if not str(item_id).strip():
            raise ValueError("ID item tidak boleh kosong!")
        if not (1400 <= int(tahun_terbit) <= date.today().year):
            raise ValueError(f"Tahun terbit {tahun_terbit} tidak valid!")

        # PRIVATE (name mangling): hanya boleh diubah lewat method class ini
        self.__item_id = str(item_id).strip().upper()
        self.__dipinjam = False
        self.__peminjam = None
        self.__jatuh_tempo = None

        # PROTECTED: boleh dipakai subclass, jangan diubah langsung dari luar
        self._judul = ""
        self._tahun_terbit = int(tahun_terbit)

        self.judul = judul  # lewat setter -> validasi dijalankan
        LibraryItem.total_item_dibuat += 1

    # ---------------------------- PROPERTY (getter/setter) --------------------
    @property
    def item_id(self) -> str:
        """ID item (read-only: tidak punya setter)."""
        return self.__item_id

    @property
    def judul(self) -> str:
        return self._judul

    @judul.setter
    def judul(self, nilai: str):
        """Setter dengan validasi: judul tidak boleh kosong."""
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Judul tidak boleh kosong!")
        self._judul = nilai.strip()

    @property
    def tahun_terbit(self) -> int:
        return self._tahun_terbit

    @property
    def is_dipinjam(self) -> bool:
        """Status ketersediaan: True jika sedang dipinjam."""
        return self.__dipinjam

    @property
    def peminjam(self):
        return self.__peminjam

    @property
    def jatuh_tempo(self):
        return self.__jatuh_tempo

    # ---------------------------- ABSTRACT MEMBERS ----------------------------
    @property
    @abstractmethod
    def jenis(self) -> str:
        """Abstract property: nama jenis item, misal 'Buku'."""

    @property
    @abstractmethod
    def masa_pinjam_hari(self) -> int:
        """Abstract property: lama peminjaman (hari) untuk jenis item ini."""

    @abstractmethod
    def hitung_denda(self, hari_terlambat: int) -> float:
        """Abstract method: tiap jenis item punya aturan denda sendiri."""

    @abstractmethod
    def get_detail(self) -> str:
        """Abstract method: representasi detail item (multi-baris 'Kunci: nilai')."""

    # ---------------------------- CONCRETE METHODS ----------------------------
    def pinjam(self, nama_peminjam: str, tanggal_pinjam=None) -> bool:
        """Menandai item dipinjam. Mengembalikan False jika sudah dipinjam."""
        if self.__dipinjam:
            return False
        tanggal_pinjam = tanggal_pinjam or date.today()
        self.__dipinjam = True
        self.__peminjam = nama_peminjam
        # masa_pinjam_hari dipanggil polimorfik: nilainya berbeda tiap subclass
        self.__jatuh_tempo = tanggal_pinjam + timedelta(days=self.masa_pinjam_hari)
        return True

    def kembalikan(self, tanggal_kembali=None) -> tuple:
        """
        Menandai item kembali ke perpustakaan.
        Return: (hari_terlambat, denda). Denda dihitung polimorfik via hitung_denda().
        """
        if not self.__dipinjam:
            raise ValueError(f"Item '{self._judul}' tidak sedang dipinjam!")
        tanggal_kembali = tanggal_kembali or date.today()
        hari_terlambat = max(0, (tanggal_kembali - self.__jatuh_tempo).days)
        denda = self.hitung_denda(hari_terlambat)

        self.__dipinjam = False
        self.__peminjam = None
        self.__jatuh_tempo = None
        return hari_terlambat, denda

    def _detail_dasar(self) -> str:
        """Helper (protected) agar subclass tidak menulis ulang bagian umum."""
        if self.__dipinjam:
            status = f"Dipinjam oleh {self.__peminjam} (jatuh tempo {self.__jatuh_tempo:%d-%m-%Y})"
        else:
            status = "Tersedia"
        return (
            f"ID: {self.item_id}\n"
            f"Jenis: {self.jenis}\n"
            f"Judul: {self._judul}\n"
            f"Tahun Terbit: {self._tahun_terbit}\n"
            f"Status: {status}"
        )

    # ---------------------------- DUNDER METHODS ------------------------------
    def __str__(self) -> str:
        status = "Dipinjam" if self.__dipinjam else "Tersedia"
        return f"[{self.item_id}] {self._judul} ({self.jenis}) - {status}"

    def __repr__(self) -> str:
        return f"{type(self).__name__}(item_id='{self.item_id}', judul='{self._judul}')"

    def __eq__(self, other):
        """Dua item dianggap sama jika ID-nya sama."""
        if isinstance(other, LibraryItem):
            return self.item_id == other.item_id
        return NotImplemented

    def __hash__(self):
        return hash(self.item_id)


# ------------------------------------------------------------------------------
# 2. SUBCLASS BOOK
# ------------------------------------------------------------------------------
class Book(LibraryItem):
    """Buku: masa pinjam 14 hari, denda Rp 1.000/hari dengan batas maksimal."""

    MASA_PINJAM = 14
    DENDA_PER_HARI = 1000
    DENDA_MAKSIMAL = 50_000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penulis: str, jumlah_halaman: int, isbn: str = ""):
        super().__init__(item_id, judul, tahun_terbit)  # panggil constructor parent
        self._penulis = penulis                          # protected
        self.__jumlah_halaman = 0                        # private
        self.jumlah_halaman = jumlah_halaman             # lewat setter -> validasi
        self._isbn = isbn

    @property
    def penulis(self) -> str:
        return self._penulis

    @property
    def jumlah_halaman(self) -> int:
        return self.__jumlah_halaman

    @jumlah_halaman.setter
    def jumlah_halaman(self, nilai: int):
        if not isinstance(nilai, int) or nilai <= 0:
            raise ValueError("Jumlah halaman harus bilangan bulat positif!")
        self.__jumlah_halaman = nilai

    # --- implementasi member abstract ---
    @property
    def jenis(self) -> str:
        return "Buku"

    @property
    def masa_pinjam_hari(self) -> int:
        return self.MASA_PINJAM

    def hitung_denda(self, hari_terlambat: int) -> float:
        if hari_terlambat <= 0:
            return 0.0
        return float(min(hari_terlambat * self.DENDA_PER_HARI, self.DENDA_MAKSIMAL))

    def get_detail(self) -> str:
        return (
            f"{self._detail_dasar()}\n"
            f"Penulis: {self._penulis}\n"
            f"Halaman: {self.__jumlah_halaman}\n"
            f"ISBN: {self._isbn or '-'}\n"
            f"Aturan: {self.MASA_PINJAM} hari, denda {format_rupiah(self.DENDA_PER_HARI)}/hari "
            f"(maks {format_rupiah(self.DENDA_MAKSIMAL)})"
        )

    def __len__(self) -> int:
        """len(buku) mengembalikan jumlah halaman (rujukan latihan_buku.py)."""
        return self.__jumlah_halaman


# ------------------------------------------------------------------------------
# 3. SUBCLASS MAGAZINE
# ------------------------------------------------------------------------------
class Magazine(LibraryItem):
    """Majalah: masa pinjam 7 hari, denda Rp 2.000/hari tanpa batas maksimal."""

    MASA_PINJAM = 7
    DENDA_PER_HARI = 2000

    def __init__(self, item_id: str, judul: str, tahun_terbit: int,
                 penerbit: str, edisi: str):
        super().__init__(item_id, judul, tahun_terbit)
        self._penerbit = penerbit
        self.__edisi = ""
        self.edisi = edisi

    @property
    def penerbit(self) -> str:
        return self._penerbit

    @property
    def edisi(self) -> str:
        return self.__edisi

    @edisi.setter
    def edisi(self, nilai: str):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Edisi tidak boleh kosong!")
        self.__edisi = nilai.strip()

    # --- implementasi member abstract (perilaku BERBEDA dari Book) ---
    @property
    def jenis(self) -> str:
        return "Majalah"

    @property
    def masa_pinjam_hari(self) -> int:
        return self.MASA_PINJAM

    def hitung_denda(self, hari_terlambat: int) -> float:
        if hari_terlambat <= 0:
            return 0.0
        return float(hari_terlambat * self.DENDA_PER_HARI)  # tanpa batas maksimal

    def get_detail(self) -> str:
        return (
            f"{self._detail_dasar()}\n"
            f"Penerbit: {self._penerbit}\n"
            f"Edisi: {self.__edisi}\n"
            f"Aturan: {self.MASA_PINJAM} hari, denda {format_rupiah(self.DENDA_PER_HARI)}/hari "
            f"(tanpa batas)"
        )