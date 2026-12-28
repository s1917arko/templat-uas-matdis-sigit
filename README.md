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


# UAS Matematika Diskrit — Halaman Interaktif

Halaman web satu berkas (`index.html`) untuk mendukung UAS Matematika Diskrit. Berisi simulasi W2 Dijkstra, MST Kruskal–Prim, W1 Pohon Biner, serta modul pilihan P1–P6 dan 30 latihan interaktif.

## Isi

- `index.html` — seluruh CSS, JavaScript, data contoh, dan cuplikan Python sudah berada dalam satu berkas.
- `.nojekyll` — meminta GitHub Pages menayangkan berkas apa adanya tanpa proses Jekyll.
- `requirements.txt` — dependensi untuk skrip Python pendamping (halaman web sendiri tidak memerlukan paket apa pun).

## Cara upload ke GitHub dan mengaktifkan GitHub Pages

1. Buat repository baru di GitHub, misalnya `uas-matdiskrit` (boleh privat atau publik; Pages publik akan tampil di pengunjung).
2. Ekstrak berkas ZIP ini, lalu upload seluruh isi folder ke root repository (pastikan `index.html` berada di root, bukan di subfolder).
3. Commit dengan pesan contoh: `Add interactive UAS Matematika Diskrit page`.
4. Buka **Settings → Pages**.
5. Pada **Build and deployment**, pilih:
   - **Source**: `Deploy from a branch`
   - **Branch**: `main`
   - **Folder**: `/ (root)`
6. Simpan. Tunggu 1–5 menit; GitHub akan menampilkan alamat halaman di bagian Pages.

## Menjalankan tanpa internet

Buka langsung `index.html` di peramban modern (Chrome, Edge, Firefox, atau Safari). Tidak ada proses build, tidak ada dependensi JavaScript, dan tidak ada pemuatan data eksternal saat halaman dibuka.

## Catatan materi

- W2: graf berbobot dan Dijkstra.
- MST: Kruskal dan Prim pada graf yang sama.
- W1: pohon biner / BST dan traversal.
- P1: kalkulator modular dan RSA mainan.
- P2: estimasi ruang kunci dan kekuatan kata sandi.
- P3: tabel kebenaran dan kesetaraan proposisi.
- P4: sifat relasi refleksif, simetris, dan transitif.
- P5: rekursi, rumus tertutup, dan induksi numerik.
- P6: visualisasi graf berbobot dari data JSON.

Skrip Python `src/`, folder `tests/`, dan `docs/LAPORAN.pdf` adalah kelompok berkas repositori terpisah dan tidak diperlukan agar `index.html` tampil di GitHub Pages.
