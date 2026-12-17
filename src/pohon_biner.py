"""TEMPLAT: pohon biner untuk memodelkan hierarki data.

Dikerjakan mahasiswa setelah mempelajari modul Pertemuan 15. Minimal:
kelas simpul, sisip, traversal (preorder, inorder, postorder), dan
tinggi pohon. Hapus pesan ini dan tulis dokumentasi Anda sendiri.
"""

"""Modul pohon biner untuk hierarki kategori rak barang gudang (W1)."""

from typing import Dict, List, Optional


class SimpulGudang:
    """Merepresentasikan satu simpul kategori atau kode rak di gudang."""

    def __init__(self, kode: int, label: str) -> None:
        """Inisialisasi simpul dengan kode numerik dan label kategori."""
        self.kode: int = kode
        self.label: str = label
        self.kiri: Optional["SimpulGudang"] = None
        self.kanan: Optional["SimpulGudang"] = None


class PohonBinerGudang:
    """Pohon biner berbasis kode rak untuk menata hierarki barang."""

    def __init__(self) -> None:
        """Inisialisasi pohon biner kosong."""
        self.akar: Optional[SimpulGudang] = None

    def kosong(self) -> bool:
        """Mengembalikan True jika pohon belum memiliki simpul akar."""
        return self.akar is None

    def sisip(self, kode: int, label: str) -> None:
        """Menyisipkan simpul baru berdasarkan urutan kode rak."""
        if self.akar is None:
            self.akar = SimpulGudang(kode, label)
            return

        sekarang = self.akar
        while True:
            if kode < sekarang.kode:
                if sekarang.kiri is None:
                    sekarang.kiri = SimpulGudang(kode, label)
                    return
                sekarang = sekarang.kiri
            elif kode > sekarang.kode:
                if sekarang.kanan is None:
                    sekarang.kanan = SimpulGudang(kode, label)
                    return
                sekarang = sekarang.kanan
            else:
                # Perbarui label jika kode rak yang sama disisipkan ulang.
                sekarang.label = label
                return

    def preorder(self) -> List[Dict[str, object]]:
        """Traversal preorder (akar, kiri, kanan)."""
        hasil: List[Dict[str, object]] = []
        self._preorder_rekursif(self.akar, hasil)
        return hasil

    def _preorder_rekursif(
        self, simpul: Optional[SimpulGudang], hasil: List[Dict[str, object]]
    ) -> None:
        """Bantuan rekursif untuk traversal preorder."""
        if simpul is None:
            return
        hasil.append({"kode": simpul.kode, "label": simpul.label})
        self._preorder_rekursif(simpul.kiri, hasil)
        self._preorder_rekursif(simpul.kanan, hasil)

    def inorder(self) -> List[Dict[str, object]]:
        """Traversal inorder (kiri, akar, kanan)."""
        hasil: List[Dict[str, object]] = []
        self._inorder_rekursif(self.akar, hasil)
        return hasil

    def _inorder_rekursif(
        self, simpul: Optional[SimpulGudang], hasil: List[Dict[str, object]]
    ) -> None:
        """Bantuan rekursif untuk traversal inorder."""
        if simpul is None:
            return
        self._inorder_rekursif(simpul.kiri, hasil)
        hasil.append({"kode": simpul.kode, "label": simpul.label})
        self._inorder_rekursif(simpul.kanan, hasil)

    def postorder(self) -> List[Dict[str, object]]:
        """Traversal postorder (kiri, kanan, akar)."""
        hasil: List[Dict[str, object]] = []
        self._postorder_rekursif(self.akar, hasil)
        return hasil

    def _postorder_rekursif(
        self, simpul: Optional[SimpulGudang], hasil: List[Dict[str, object]]
    ) -> None:
        """Bantuan rekursif untuk traversal postorder."""
        if simpul is None:
            return
        self._postorder_rekursif(simpul.kiri, hasil)
        self._postorder_rekursif(simpul.kanan, hasil)
        hasil.append({"kode": simpul.kode, "label": simpul.label})

    def tinggi_pohon(self) -> int:
        """Menghitung tinggi pohon (pohon kosong = -1, satu simpul = 0)."""
        return self._tinggi_rekursif(self.akar)

    def _tinggi_rekursif(self, simpul: Optional[SimpulGudang]) -> int:
        """Bantuan rekursif untuk menghitung tinggi berdasarkan jumlah sisi."""
        if simpul is None:
            return -1
        tinggi_kiri = self._tinggi_rekursif(simpul.kiri)
        tinggi_kanan = self._tinggi_rekursif(simpul.kanan)
        return 1 + max(tinggi_kiri, tinggi_kanan)

    def hitung_simpul(self) -> int:
        """Mengembalikan total jumlah simpul pada pohon."""
        return len(self.inorder())


def buat_hierarki_gudang_contoh() -> PohonBinerGudang:
    """Membuat contoh hierarki kategori barang gudang dengan 11 simpul."""
    pohon = PohonBinerGudang()
    data_rak = [
        (50, "Gudang Induk"),
        (25, "Barang Kering"),
        (75, "Barang Dingin"),
        (12, "Beras dan Biji"),
        (35, "Kemasan Kaleng"),
        (60, "Produk Susu"),
        (88, "Daging Beku"),
        (8, "Karung Beras"),
        (30, "Sarden Kaleng"),
        (68, "Keju Olahan"),
        (95, "Ikan Beku"),
    ]
    for kode, label in data_rak:
        pohon.sisip(kode, label)
    return pohon


def format_daftar_simpul(item_list: List[Dict[str, object]]) -> str:
    """Mengubah daftar simpul menjadi teks ringkas kode dan label."""
    return " -> ".join(f"{item['kode']}:{item['label']}" for item in item_list)


if __name__ == "__main__":
    pohon_utama = buat_hierarki_gudang_contoh()
    print("=== Hierarki Kategori Rak Gudang (W1) ===")
    print(f"Total simpul : {pohon_utama.hitung_simpul()}")
    print(f"Tinggi pohon : {pohon_utama.tinggi_pohon()}")
    print(f"Preorder     : {format_daftar_simpul(pohon_utama.preorder())}")
    print(f"Inorder      : {format_daftar_simpul(pohon_utama.inorder())}")
    print(f"Postorder    : {format_daftar_simpul(pohon_utama.postorder())}")
