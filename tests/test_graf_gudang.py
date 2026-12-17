"""Unit test untuk modul rute pengiriman barang antargudang (W2)."""

import unittest

from src.graf_gudang import GrafGudang, buat_graf_gudang_contoh


class TestGrafGudang(unittest.TestCase):
    """Kumpulan pengujian kasus utama dan kasus batas algoritma Dijkstra."""

    def setUp(self) -> None:
        """Menyiapkan graf 7 gudang standar sebelum tiap pengujian."""
        self.graf = buat_graf_gudang_contoh()

    def test_jumlah_simpul_dan_sisi_graf_utama(self) -> None:
        """Memastikan graf utama memiliki minimal 7 simpul dan 10 sisi."""
        simpul = list(self.graf.tetangga.keys())
        self.assertEqual(len(simpul), 7)

        total_derajat = sum(len(sisi) for sisi in self.graf.tetangga.values())
        jumlah_sisi_tak_berarah = total_derajat // 2
        self.assertEqual(jumlah_sisi_tak_berarah, 10)

    def test_biaya_dan_jalur_terpendek_dari_a(self) -> None:
        """Memverifikasi hasil akhir Dijkstra cocok dengan hitung tangan."""
        biaya, prev, tabel = self.graf.dijkstra_dengan_tabel("A")

        self.assertEqual(biaya["A"], 0)
        self.assertEqual(biaya["C"], 2)
        self.assertEqual(biaya["B"], 3)
        self.assertEqual(biaya["D"], 8)
        self.assertEqual(biaya["E"], 10)
        self.assertEqual(biaya["F"], 12)
        self.assertEqual(biaya["G"], 14)

        self.assertEqual(
            self.graf.rekonstruksi_jalur(prev, "A", "B"),
            ["A", "C", "B"],
        )
        self.assertEqual(
            self.graf.rekonstruksi_jalur(prev, "A", "G"),
            ["A", "C", "B", "D", "G"],
        )
        self.assertEqual(len(tabel), 7)
        self.assertEqual(tabel[0]["dipilih"], "A")
        self.assertEqual(tabel[1]["dipilih"], "C")
        self.assertEqual(tabel[2]["dipilih"], "B")

    def test_kasus_batas_simpul_tak_terjangkau_graf_tak_terhubung(self) -> None:
        """Menguji simpul terisolasi (tak terjangkau) pada graf tak terhubung."""
        self.graf.tambah_simpul("H")
        biaya, prev, _ = self.graf.dijkstra_dengan_tabel("A")

        self.assertEqual(biaya["H"], float("inf"))
        self.assertIsNone(prev["H"])
        self.assertEqual(self.graf.rekonstruksi_jalur(prev, "A", "H"), [])

    def test_kasus_batas_bobot_negatif_ditolak(self) -> None:
        """Menguji bahwa bobot sisi negatif memicu ValueError."""
        self.graf.tambah_sisi("F", "G", -3)
        with self.assertRaises(ValueError):
            self.graf.dijkstra_dengan_tabel("A")

    def test_kasus_batas_simpul_asal_tidak_ada(self) -> None:
        """Menguji simpul asal yang tidak terdaftar memicu KeyError."""
        with self.assertRaises(KeyError):
            self.graf.dijkstra_dengan_tabel("Z")

    def test_kasus_batas_asal_sama_dengan_tujuan(self) -> None:
        """Menguji jalur dari simpul ke dirinya sendiri memiliki biaya 0."""
        biaya, prev, _ = self.graf.dijkstra_dengan_tabel("A")
        self.assertEqual(biaya["A"], 0)
        self.assertEqual(self.graf.rekonstruksi_jalur(prev, "A", "A"), ["A"])


if __name__ == "__main__":
    unittest.main()
