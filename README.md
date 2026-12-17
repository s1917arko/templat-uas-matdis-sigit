# Optimasi Rute Pengiriman Barang Antargudang, Hierarki Pohon Biner, dan RSA Mainan

Program ini memodelkan jaringan rute pengiriman barang antargudang dengan algoritma Dijkstra, menata hierarki kategori rak dengan pohon biner, serta menyediakan kalkulator modular dan RSA mainan untuk keperluan edukasi.

Proyek UAS Matematika Diskrit, [Program Studi: Teknik Informatika / Sistem Informasi], STMIK Antar Bangsa, [Tahun: 2026].

- Penulis: [Nama Mahasiswa (NIM)]
- Jalur: A perorangan
- Dosen pengampu: [Nama Dosen]

## Ringkasan

Proyek portofolio Jalur A ini menyelesaikan masalah penentuan rute pengiriman berbiaya minimum pada jaringan sintetis 7 gudang dan 10 jalur pengiriman (satuan biaya: ribu rupiah) menggunakan model graf berbobot tak berarah dan algoritma Dijkstra (W2). Selain itu, proyek ini memodelkan hierarki 11 kode rak barang menggunakan struktur pohon biner (W1) serta mengimplementasikan kalkulator modular dan enkripsi/dekripsi RSA mainan berbasis bilangan prima kecil (P1). Seluruh skrip dilengkapi pengujian otomatis `unittest` yang mencakup kasus batas dan dapat dijalankan melalui GitHub Actions.

## Prasyarat

- Python 3.8 atau lebih baru.
- Pustaka tambahan: tidak ada (seluruh kode hanya memakai pustaka standar Python).

## Cara menjalankan

Jalankan perintah berikut dari folder utama repositori:

```bash
# Menjalankan seluruh uji otomatis (W1, W2, dan P1)
python -m unittest discover -s tests -v

# Menjalankan masing-masing skrip program
python src/pohon_biner.py
python src/graf_gudang.py
python src/rsa_modular.py
```

## Contoh keluaran

Berikut adalah ringkasan keluaran nyata dari skrip utama W2 (`src/graf_gudang.py`):

```text
Ringkasan jalur termurah:
- A ke A: biaya 0  | jalur: A
- A ke B: biaya 3  | jalur: A -> C -> B
- A ke C: biaya 2  | jalur: A -> C
- A ke D: biaya 8  | jalur: A -> C -> B -> D
- A ke E: biaya 10 | jalur: A -> C -> E
- A ke F: biaya 12 | jalur: A -> C -> F
- A ke G: biaya 14 | jalur: A -> C -> B -> D -> G
```

*(Tempelkan keluaran penuh dari terminal Anda untuk `pohon_biner.py` dan `rsa_modular.py` di sini setelah Anda menjalankannya secara lokal.)*

## Struktur repositori

- `src/` : kode program (`pohon_biner.py`, `graf_gudang.py`, `rsa_modular.py`)
- `tests/` : uji otomatis berbasis `unittest` (`test_pohon_biner.py`, `test_graf_gudang.py`, `test_rsa_modular.py`)
- `docs/` : laporan teknis (`LAPORAN.md` dan `LAPORAN.pdf`)
- `data/` : data contoh (sintetis, tanpa data pribadi)
- `.github/workflows/` : alur kerja GitHub Actions untuk menjalankan `unittest` dan skrip W2 otomatis

## Cara memakai repositori ini untuk belajar

1. Mulai dengan membaca `src/pohon_biner.py` dan `tests/test_pohon_biner.py` untuk memahami struktur simpul, penyisipan BST, perhitungan tinggi pohon, serta traversal preorder, inorder, dan postorder.
2. Lanjutkan ke `src/graf_gudang.py` untuk mempelajari representasi *adjacency list*, antrean prioritas (`heapq`), relaksasi sisi Dijkstra, dan pencatatan tabel iterasi.
3. Pelajari `src/rsa_modular.py` untuk melihat penerapan algoritma Euclid, Extended GCD, invers modular, dan eksponensiasi modular.
4. Bagian yang cocok diubah untuk eksperimen: ubah bobot sisi pada `buat_graf_gudang_contoh()` (misalnya hapus sisi `B-D` atau turunkan biaya `F-G`) untuk melihat perubahan rute termurah secara langsung.

## Keterbatasan dan ide pengembangan

- Bobot graf W2 hanya memodelkan biaya dalam ribu rupiah tanpa memasukkan kapasitas kendaraan, waktu tempuh, atau kemacetan.
- Algoritma Dijkstra menolak bobot negatif; pengembangan lanjutan dapat menambahkan algoritma Bellman-Ford.
- Pohon biner W1 belum memiliki penyeimbangan otomatis (seperti AVL Tree).
- RSA mainan P1 memakai bilangan prima kecil ($p = 61, q = 53$) tanpa *padding* acak sehingga hanya untuk pembelajaran, bukan untuk keamanan nyata.

## Sitasi, sumber, dan lisensi

Kode: lisensi MIT (lihat `LICENSE`). Laporan: CC BY 4.0.

Sumber yang dipakai:
- Rosen, K. H. (2019). *Discrete Mathematics and Its Applications* (8th ed.). McGraw-Hill Education.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.

## Pernyataan penggunaan AI

Lihat `PERNYATAAN.md`.
