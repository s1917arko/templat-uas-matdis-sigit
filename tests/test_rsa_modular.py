"""Unit test untuk modul kalkulator modular dan RSA mainan (P1)."""

import unittest

from src.rsa_modular import (
    buat_kunci_rsa,
    dekripsi_teks,
    enkripsi_teks,
    gcd_euclidean,
    invers_modular,
)


class TestRsaModular(unittest.TestCase):
    """Kumpulan pengujian kalkulator modular dan alur RSA mainan."""

    def test_gcd_euclidean_standar_dan_negatif(self) -> None:
        """Menguji perhitungan GCD pada bilangan positif, nol, dan negatif."""
        self.assertEqual(gcd_euclidean(252, 105), 21)
        self.assertEqual(gcd_euclidean(17, 3120), 1)
        self.assertEqual(gcd_euclidean(-48, 18), 6)
        self.assertEqual(gcd_euclidean(0, 15), 15)

    def test_invers_modular_valid_dan_kasus_batas(self) -> None:
        """Menguji invers modular valid serta penolakan saat gcd != 1."""
        inv = invers_modular(7, 26)
        self.assertEqual((7 * inv) % 26, 1)

        with self.assertRaises(ValueError):
            invers_modular(6, 12)

        with self.assertRaises(ValueError):
            invers_modular(5, 1)

    def test_enkripsi_dan_dekripsi_teks_kembali_utuh(self) -> None:
        """Memastikan teks pendek terenkripsi dan terdekripsi kembali utuh."""
        kunci = buat_kunci_rsa(p=61, q=53, calon_e=17)
        pesan_asli = "GUDANG-A1 Rute-07"

        cipher = enkripsi_teks(pesan_asli, kunci["e"], kunci["n"])
        self.assertNotEqual(cipher, [ord(c) for c in pesan_asli])

        hasil_dekripsi = dekripsi_teks(cipher, kunci["d"], kunci["n"])
        self.assertEqual(hasil_dekripsi, pesan_asli)

    def test_kasus_batas_prima_tidak_valid_dan_modulus_kecil(self) -> None:
        """Menguji input prima tidak valid serta karakter yang melampaui n."""
        with self.assertRaises(ValueError):
            buat_kunci_rsa(p=9, q=53, calon_e=17)

        kunci_kecil = buat_kunci_rsa(p=5, q=7, calon_e=5)
        # n = 35; karakter 'A' memiliki ord('A') = 65 >= 35.
        with self.assertRaises(ValueError):
            enkripsi_teks("A", kunci_kecil["e"], kunci_kecil["n"])


if __name__ == "__main__":
    unittest.main()
