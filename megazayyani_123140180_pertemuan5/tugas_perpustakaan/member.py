# ==============================================================================
# member.py
# Class Member (anggota perpustakaan) yang meminjam & mengembalikan item
# ==============================================================================

from library_item import LibraryItem, format_rupiah


class Member:
    """
    Anggota perpustakaan.

    Semua operasi mengembalikan tuple (berhasil: bool, pesan: str) sehingga
    logika bisnis terpisah dari tampilan (UI diurus oleh main.py).
    """

    # ATRIBUT CLASS
    MAKS_PINJAMAN = 3
    total_anggota = 0

    def __init__(self, id_anggota: str, nama: str):
        if not nama.strip():
            raise ValueError("Nama anggota tidak boleh kosong!")
        self.__id_anggota = id_anggota.strip().upper()   # private
        self.nama = nama.strip()                         # public
        self.__item_dipinjam = []                        # private: daftar item aktif
        self._total_denda = 0.0                          # protected
        Member.total_anggota += 1

    # ---------------------------- PROPERTY ------------------------------------
    @property
    def id_anggota(self) -> str:
        return self.__id_anggota

    @property
    def item_dipinjam(self) -> list:
        """Mengembalikan SALINAN list agar list asli tidak bisa diubah dari luar."""
        return list(self.__item_dipinjam)

    @property
    def jumlah_pinjaman(self) -> int:
        return len(self.__item_dipinjam)

    @property
    def total_denda(self) -> float:
        return self._total_denda

    # ---------------------------- METHOD BISNIS -------------------------------
    def pinjam(self, item: LibraryItem, tanggal_pinjam=None) -> tuple:
        if not isinstance(item, LibraryItem):
            raise TypeError("Hanya objek LibraryItem yang dapat dipinjam!")
        if self.jumlah_pinjaman >= self.MAKS_PINJAMAN:
            return False, (f"{self.nama} sudah mencapai batas {self.MAKS_PINJAMAN} pinjaman "
                           f"aktif. Kembalikan item lain terlebih dahulu.")
        if not item.pinjam(self.nama, tanggal_pinjam):
            return False, f"'{item.judul}' sedang dipinjam oleh {item.peminjam}."

        self.__item_dipinjam.append(item)
        return True, (f"{self.nama} meminjam '{item.judul}' "
                      f"(jatuh tempo {item.jatuh_tempo:%d-%m-%Y}).")

    def kembalikan(self, item: LibraryItem, tanggal_kembali=None) -> tuple:
        if item not in self.__item_dipinjam:
            return False, f"{self.nama} tidak sedang meminjam '{item.judul}'."

        hari_terlambat, denda = item.kembalikan(tanggal_kembali)  # polimorfik
        self.__item_dipinjam.remove(item)
        self._total_denda += denda

        pesan = f"{self.nama} mengembalikan '{item.judul}'."
        if hari_terlambat > 0:
            pesan += f" Terlambat {hari_terlambat} hari, denda {format_rupiah(denda)}."
        else:
            pesan += " Tepat waktu, tanpa denda."
        return True, pesan

    # ---------------------------- DUNDER --------------------------------------
    def __str__(self) -> str:
        return (f"Anggota {self.__id_anggota}: {self.nama} | "
                f"Pinjaman aktif: {self.jumlah_pinjaman}/{self.MAKS_PINJAMAN} | "
                f"Total denda: {format_rupiah(self._total_denda)}")

    def __repr__(self) -> str:
        return f"Member(id_anggota='{self.__id_anggota}', nama='{self.nama}')"