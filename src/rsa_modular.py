"""Modul kalkulator modular dan RSA mainan untuk keperluan edukasi (P1)."""

from typing import Dict, List, Tuple


def gcd_euclidean(a: int, b: int) -> int:
    """Menghitung pembagi persekutuan terbesar (GCD) dari dua bilangan bulat."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Mengembalikan (g, x, y) sehingga a*x + b*y = g = gcd(a, b)."""
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y


def invers_modular(a: int, m: int) -> int:
    """Menghitung invers modular dari a modulo m jika gcd(a, m) == 1."""
    if m <= 1:
        raise ValueError("Modulus m harus lebih besar dari 1.")
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError(
            f"Invers modular tidak ada karena gcd({a}, {m}) = {g} != 1."
        )
    return x % m


def adalah_prima_kecil(bilangan: int) -> bool:
    """Memeriksa keprimaan bilangan bulat secara sederhana untuk RSA mainan."""
    if bilangan < 2:
        return False
    if bilangan in (2, 3):
        return True
    if bilangan % 2 == 0 or bilangan % 3 == 0:
        return False
    pembagi = 5
    while pembagi * pembagi <= bilangan:
        if bilangan % pembagi == 0 or bilangan % (pembagi + 2) == 0:
            return False
        pembagi += 6
    return True


def pilih_eksponen_publik(phi_n: int, calon_e: int = 17) -> int:
    """Memilih eksponen publik e yang koprima dengan phi(n)."""
    if phi_n <= 2:
        raise ValueError("Nilai phi(n) terlalu kecil untuk memilih e.")
    if 1 < calon_e < phi_n and gcd_euclidean(calon_e, phi_n) == 1:
        return calon_e
    for e in range(3, phi_n, 2):
        if gcd_euclidean(e, phi_n) == 1:
            return e
    raise ValueError("Tidak ditemukan eksponen publik e yang valid.")


def buat_kunci_rsa(
    p: int = 61, q: int = 53, calon_e: int = 17
) -> Dict[str, int]:
    """Membangkitkan pasangan kunci publik dan privat untuk RSA mainan."""
    if not (adalah_prima_kecil(p) and adalah_prima_kecil(q)):
        raise ValueError("Parameter p dan q harus berupa bilangan prima.")
    if p == q:
        raise ValueError("Parameter p dan q sebaiknya berbeda.")

    n = p * q
    phi_n = (p - 1) * (q - 1)
    e = pilih_eksponen_publik(phi_n, calon_e=calon_e)
    d = invers_modular(e, phi_n)

    return {
        "p": p,
        "q": q,
        "n": n,
        "phi_n": phi_n,
        "e": e,
        "d": d,
    }


def enkripsi_teks(teks: str, e: int, n: int) -> List[int]:
    """Mengenkripsi teks pendek menjadi daftar bilangan terenkripsi."""
    cipher: List[int] = []
    for karakter in teks:
        nilai_kode = ord(karakter)
        if nilai_kode >= n:
            raise ValueError(
                f"Kode karakter '{karakter}' ({nilai_kode}) >= n ({n}). "
                "Gunakan prima p dan q yang lebih besar."
            )
        cipher.append(pow(nilai_kode, e, n))
    return cipher


def dekripsi_teks(cipher: List[int], d: int, n: int) -> str:
    """Mendekripsi daftar bilangan terenkripsi kembali menjadi teks asli."""
    karakter_hasil: List[str] = []
    for angka in cipher:
        nilai_kode = pow(angka, d, n)
        karakter_hasil.append(chr(nilai_kode))
    return "".join(karakter_hasil)


if __name__ == "__main__":
    print("=== Kalkulator Modular & RSA Mainan (P1) ===")
    x_val, y_val = 252, 105
    print(f"GCD({x_val}, {y_val}) = {gcd_euclidean(x_val, y_val)}")
    inv = invers_modular(7, 26)
    print(f"Invers modular 7 mod 26 = {inv} (cek: (7 * {inv}) mod 26 = {(7 * inv) % 26})")

    kunci = buat_kunci_rsa(p=61, q=53, calon_e=17)
    pesan_awal = "GUDANG-A1"
    sandi = enkripsi_teks(pesan_awal, kunci["e"], kunci["n"])
    pesan_kembali = dekripsi_teks(sandi, kunci["d"], kunci["n"])

    print(f"Kunci publik (e, n) = ({kunci['e']}, {kunci['n']})")
    print(f"Kunci privat (d, n) = ({kunci['d']}, {kunci['n']})")
    print(f"Pesan awal          : {pesan_awal}")
    print(f"Ciphertext          : {sandi}")
    print(f"Hasil dekripsi      : {pesan_kembali}")
