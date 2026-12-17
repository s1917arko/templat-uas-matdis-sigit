"""Modul rute pengiriman barang antargudang menggunakan algoritma Dijkstra."""

import heapq
from typing import Dict, List, Optional, Tuple


class GrafGudang:
    """Representasi graf berbobot tak berarah antar titik gudang."""

    def __init__(self) -> None:
        """Inisialisasi adjacency list kosong."""
        self.tetangga: Dict[str, List[Tuple[str, float]]] = {}

    def tambah_simpul(self, simpul: str) -> None:
        """Menambahkan simpul gudang baru jika belum ada."""
        if simpul not in self.tetangga:
            self.tetangga[simpul] = []

    def tambah_sisi(self, asal: str, tujuan: str, bobot: float) -> None:
        """Menambahkan jalur dua arah beserta bobot biaya pengiriman."""
        self.tambah_simpul(asal)
        self.tambah_simpul(tujuan)
        self.tetangga[asal].append((tujuan, bobot))
        self.tetangga[tujuan].append((asal, bobot))

    def validasi_bobot_non_negatif(self) -> None:
        """Memastikan tidak ada bobot negatif pada graf."""
        for asal, daftar_sisi in self.tetangga.items():
            for tujuan, bobot in daftar_sisi:
                if bobot < 0:
                    raise ValueError(
                        f"Bobot negatif tidak didukung Dijkstra: "
                        f"{asal}-{tujuan} ({bobot})"
                    )

    def dijkstra_dengan_tabel(
        self, asal: str
    ) -> Tuple[Dict[str, float], Dict[str, Optional[str]], List[Dict[str, str]]]:
        """Menjalankan Dijkstra dan mencatat snapshot setiap iterasi."""
        if asal not in self.tetangga:
            raise KeyError(f"Simpul asal '{asal}' tidak ditemukan di graf.")

        self.validasi_bobot_non_negatif()

        jarak: Dict[str, float] = {s: float("inf") for s in self.tetangga}
        sebelumnya: Dict[str, Optional[str]] = {s: None for s in self.tetangga}
        jarak[asal] = 0.0

        dikunjungi = set()
        antrean: List[Tuple[float, str]] = [(0.0, asal)]
        baris_tabel: List[Dict[str, str]] = []
        iterasi = 0

        while antrean:
            biaya_kini, u = heapq.heappop(antrean)
            if u in dikunjungi:
                continue

            iterasi += 1
            dikunjungi.add(u)

            for v, bobot in self.tetangga[u]:
                if v in dikunjungi:
                    continue
                calon_biaya = biaya_kini + bobot
                if calon_biaya < jarak[v]:
                    jarak[v] = calon_biaya
                    sebelumnya[v] = u
                    heapq.heappush(antrean, (calon_biaya, v))

            baris_tabel.append(
                self._buat_baris_iterasi(
                    iterasi=iterasi,
                    simpul_dipilih=u,
                    jarak=jarak,
                    sebelumnya=sebelumnya,
                    dikunjungi=dikunjungi,
                )
            )

        return jarak, sebelumnya, baris_tabel

    def _buat_baris_iterasi(
        self,
        iterasi: int,
        simpul_dipilih: str,
        jarak: Dict[str, float],
        sebelumnya: Dict[str, Optional[str]],
        dikunjungi: set,
    ) -> Dict[str, str]:
        """Membentuk satu baris data tabel iterasi yang mudah dibaca."""
        baris: Dict[str, str] = {
            "iterasi": str(iterasi),
            "dipilih": simpul_dipilih,
        }
        for simpul in sorted(self.tetangga.keys()):
            nilai = jarak[simpul]
            prev = sebelumnya[simpul] if sebelumnya[simpul] else "-"
            label_nilai = "inf" if nilai == float("inf") else f"{nilai:g}"
            sel = f"{label_nilai} ({prev})"
            if simpul in dikunjungi:
                sel = f"[{sel}]"
            baris[simpul] = sel
        return baris

    def rekonstruksi_jalur(
        self, sebelumnya: Dict[str, Optional[str]], asal: str, tujuan: str
    ) -> List[str]:
        """Mengembalikan urutan simpul dari asal ke tujuan, atau kosong jika tak terjangkau."""
        if asal == tujuan:
            return [asal]
        if sebelumnya.get(tujuan) is None:
            return []

        jalur: List[str] = []
        curr: Optional[str] = tujuan
        while curr is not None:
            jalur.append(curr)
            if curr == asal:
                break
            curr = sebelumnya.get(curr)

        jalur.reverse()
        return jalur if jalur and jalur[0] == asal else []


def buat_graf_gudang_contoh() -> GrafGudang:
    """Membuat contoh graf 7 gudang dan 10 jalur pengiriman."""
    graf = GrafGudang()
    sisi_data = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "C", 1),
        ("B", "D", 5),
        ("C", "E", 8),
        ("C", "F", 10),
        ("D", "E", 2),
        ("D", "G", 6),
        ("E", "F", 2),
        ("F", "G", 3),
    ]
    for asal, tujuan, bobot in sisi_data:
        graf.tambah_sisi(asal, tujuan, bobot)
    return graf


def cetak_tabel_iterasi(tabel: List[Dict[str, str]], simpul_terurut: List[str]) -> None:
    """Mencetak tabel iterasi ke layar."""
    header = ["Iter", "Dipilih"] + simpul_terurut
    print(" | ".join(f"{h:<10}" for h in header))
    print("-" * (13 * len(header)))
    for baris in tabel:
        kolom = [baris["iterasi"], baris["dipilih"]] + [baris[s] for s in simpul_terurut]
        print(" | ".join(f"{k:<10}" for k in kolom))


if __name__ == "__main__":
    graf_utama = buat_graf_gudang_contoh()
    titik_awal = "A"
    biaya_akhir, jalur_prev, tabel_iterasi = graf_utama.dijkstra_dengan_tabel(titik_awal)
    daftar_simpul = sorted(graf_utama.tetangga.keys())

    print(f"=== Hasil Dijkstra dari Gudang {titik_awal} (satuan: ribu rupiah) ===")
    cetak_tabel_iterasi(tabel_iterasi, daftar_simpul)

    print("\nRingkasan jalur termurah:")
    for tujuan in daftar_simpul:
        jalur = graf_utama.rekonstruksi_jalur(jalur_prev, titik_awal, tujuan)
        teks_jalur = " -> ".join(jalur) if jalur else "Tidak terjangkau"
        biaya = "inf" if biaya_akhir[tujuan] == float("inf") else f"{biaya_akhir[tujuan]:g}"
        print(f"- {titik_awal} ke {tujuan}: biaya {biaya} | jalur: {teks_jalur}")
