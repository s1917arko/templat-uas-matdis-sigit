"""Tempat uji untuk src/pohon_biner.py (diisi mahasiswa)."""
"""Unit test untuk modul pohon biner hierarki kategori rak gudang (W1)."""

import unittest

from src.pohon_biner import PohonBinerGudang, buat_hierarki_gudang_contoh


class TestPohonBinerGudang(unittest.TestCase):
    """Kumpulan pengujian pohon biner untuk hierarki kategori barang gudang."""

    def setUp(self) -> None:
        """Menyiapkan pohon kosong dan contoh hierarki 11 simpul."""
        self.pohon_kosong = PohonBinerGudang()
        self.pohon_utama = buat_hierarki_gudang_contoh()

    def test_pohon_kosong_dan_satu_simpul(self) -> None:
        """Menguji kondisi pohon kosong serta pohon dengan satu simpul akar."""
        self.assertTrue(self.pohon_kosong.kosong())
        self.assertEqual(self.pohon_kosong.hitung_simpul(), 0)
        self.assertEqual(self.pohon_kosong.tinggi_pohon(), -1)
        self.assertEqual(self.pohon_kosong.preorder(), [])
        self.assertEqual(self.pohon_kosong.inorder(), [])
        self.assertEqual(self.pohon_kosong.postorder(), [])

        self.pohon_kosong.sisip(50, "Gudang Induk")
        self.assertFalse(self.pohon_kosong.kosong())
        self.assertEqual(self.pohon_kosong.hitung_simpul(), 1)
        self.assertEqual(self.pohon_kosong.tinggi_pohon(), 0)

    def test_jumlah_simpul_dan_tinggi_hierarki_utama(self) -> None:
        """Memastikan hierarki utama memiliki 11 simpul dan tinggi yang sesuai."""
        self.assertFalse(self.pohon_utama.kosong())
        self.assertEqual(self.pohon_utama.hitung_simpul(), 11)
        self.assertEqual(self.pohon_utama.tinggi_pohon(), 3)

    def test_urutan_traversal_preorder_inorder_postorder(self) -> None:
        """Memverifikasi urutan traversal preorder, inorder, dan postorder."""
        kode_preorder = [item["kode"] for item in self.pohon_utama.preorder()]
        kode_inorder = [item["kode"] for item in self.pohon_utama.inorder()]
        kode_postorder = [item["kode"] for item in self.pohon_utama.postorder()]

        self.assertEqual(
            kode_preorder,
            [50, 25, 12, 8, 35, 30, 75, 60, 68, 88, 95],
        )
        self.assertEqual(
            kode_inorder,
            [8, 12, 25, 30, 35, 50, 60, 68, 75, 88, 95],
        )
        self.assertEqual(
            kode_postorder,
            [8, 12, 30, 35, 25, 68, 60, 95, 88, 75, 50],
        )

    def test_pembaruan_label_kode_yang_sama(self) -> None:
        """Memastikan menyisipkan kode rak yang sudah ada memperbarui label."""
        self.pohon_utama.sisip(30, "Sarden Kaleng Premium")
        self.assertEqual(self.pohon_utama.hitung_simpul(), 11)

        data_inorder = {
            item["kode"]: item["label"] for item in self.pohon_utama.inorder()
        }
        self.assertEqual(data_inorder[30], "Sarden Kaleng Premium")


if __name__ == "__main__":
    unittest.main()
