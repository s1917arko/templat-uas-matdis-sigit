"""Uji otomatis untuk src/contoh_dijkstra.py (pustaka standar unittest)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FOLDER_UTAMA / "src"))

import contoh_dijkstra as cd  # noqa: E402


class UjiDijkstra(unittest.TestCase):
    def test_jarak_jaringan_contoh(self):
        graf = cd.muat_graf(cd.DATA)
        jarak, _ = cd.dijkstra(graf, "A")
        harapan = {"A": 0, "B": 7, "C": 15, "D": 5, "E": 13, "F": 14, "G": 25}
        self.assertEqual(jarak, harapan)

    def test_rute_ke_g(self):
        graf = cd.muat_graf(cd.DATA)
        _, asal = cd.dijkstra(graf, "A")
        self.assertEqual(cd.rute(asal, "G"), ["A", "B", "E", "G"])

    def test_simpul_tak_terjangkau(self):
        graf = {"A": {"B": 1}, "B": {"A": 1}, "C": {}}
        jarak, _ = cd.dijkstra(graf, "A")
        self.assertEqual(jarak["C"], float("inf"))

    def test_bobot_negatif_ditolak(self):
        data = {"sisi": [["A", "B", -1]]}
        with tempfile.TemporaryDirectory() as folder:
            berkas = Path(folder) / "negatif.json"
            berkas.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(ValueError):
                cd.muat_graf(berkas)


if __name__ == "__main__":
    unittest.main()
