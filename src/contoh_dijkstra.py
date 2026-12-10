"""Contoh skrip: Algoritma Dijkstra pada data jaringan (JSON).

Jalankan dari folder utama repositori:
    python src/contoh_dijkstra.py
Ganti data/jaringan_contoh.json dengan data kasus Anda.
"""
import heapq
import json
from pathlib import Path

FOLDER_UTAMA = Path(__file__).resolve().parent.parent
DATA = FOLDER_UTAMA / "data" / "jaringan_contoh.json"


def muat_graf(jalur):
    """Membaca daftar sisi dari JSON, mengembalikan daftar ketetanggaan."""
    with open(jalur, encoding="utf-8") as f:
        sisi = json.load(f)["sisi"]
    graf = {}
    for a, b, w in sisi:
        if w < 0:
            raise ValueError("Bobot negatif tidak didukung Dijkstra")
        graf.setdefault(a, {})[b] = w
        graf.setdefault(b, {})[a] = w
    return graf


def dijkstra(graf, sumber):
    """Mengembalikan (jarak, asal) dari simpul sumber ke semua simpul."""
    jarak = {v: float("inf") for v in graf}
    jarak[sumber] = 0
    asal = {sumber: None}
    antrean = [(0, sumber)]
    while antrean:
        d, u = heapq.heappop(antrean)
        if d > jarak[u]:
            continue
        for v, w in graf[u].items():
            if d + w < jarak[v]:
                jarak[v] = d + w
                asal[v] = u
                heapq.heappush(antrean, (jarak[v], v))
    return jarak, asal


def rute(asal, tujuan):
    """Menelusuri rute dari sumber ke tujuan lewat catatan asal."""
    jalur = []
    while tujuan is not None:
        jalur.append(tujuan)
        tujuan = asal[tujuan]
    return jalur[::-1]


def utama():
    graf = muat_graf(DATA)
    jarak, asal = dijkstra(graf, "A")
    print("Jarak dari A:")
    for simpul in sorted(jarak):
        print("  " + simpul + ": " + str(jarak[simpul]))
    print("Rute A ke G: " + " -> ".join(rute(asal, "G")))


if __name__ == "__main__":
    utama()
