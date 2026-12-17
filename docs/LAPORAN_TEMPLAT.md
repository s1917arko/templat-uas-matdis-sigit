# Optimasi Rute Pengiriman Barang Antargudang dengan Algoritma Dijkstra, Hierarki Pohon Biner, dan Kalkulator RSA Mainan

**Laporan Teknis UAS Matematika Diskrit — Portofolio Jalur A (Perorangan)**

| Keterangan | Detail |
| :--- | :--- |
| **Penulis** | [Nama Mahasiswa] ([NIM]) |
| **Program Studi** | Teknik Informatika / Sistem Informasi |
| **Jalur Proyek** | Jalur A — Perorangan |
| **Institusi** | STMIK Antar Bangsa (Semester 3) |
| **Dosen Pengampu** | [Nama Dosen] |
| **Repositori** | Repositori GitHub Privat (Templat UAS) |

---

## Abstrak

Distribusi barang antargudang memerlukan penentuan rute berbiaya minimum agar operasional pengiriman efisien. Laporan ini memodelkan jaringan 7 gudang dan 10 jalur pengiriman sintetis (satuan biaya: ribu rupiah) sebagai graf berbobot tak berarah, lalu menerapkan algoritma Dijkstra untuk mencari rute termurah dari Gudang Pusat (A) ke seluruh titik tujuan. Selain itu, proyek ini mengimplementasikan pohon biner 11 simpul untuk hierarki kategori rak barang (W1) serta kalkulator modular dan RSA mainan (P1) untuk edukasi pengamanan pesan pengiriman pendek. Pengujian otomatis berbasis `unittest` lulus pada seluruh kasus utama dan kasus batas, dan tabel iterasi program cocok sepenuhnya dengan hitung tangan. Hasil analisis menunjukkan rute termurah ke Gudang Cabang 2 (G) bernilai 14 melalui jalur `A -> C -> B -> D -> G`. Uji sensitivitas membuktikan pemutusan jalur kritis `B–D` menaikkan biaya ke `G` menjadi 15, serta penghapusan bobot non-negatif tidak didukung Dijkstra.

---

## 1. Pendahuluan

Pengelolaan jaringan distribusi barang antargudang menuntut ketepatan dalam memilih jalur pengiriman agar biaya operasional dapat ditekan tanpa mengabaikan keterhubungan antartitik. Ketika jumlah gudang dan pilihan jalur meningkat, penentuan rute secara intuitif berisiko menghasilkan biaya yang lebih tinggi daripada jalur optimal yang tersedia.

Proyek portofolio Jalur A ini bertujuan membangun tiga modul solusi Matematika Diskrit berbasis Python yang dapat diuji secara otomatis:
1. **W1:** menata hierarki kategori kode rak barang dengan pohon biner (`src/pohon_biner.py`).
2. **W2:** studi kasus utama penentuan rute pengiriman termurah antargudang dengan algoritma Dijkstra (`src/graf_gudang.py`).
3. **P1:** skrip pilihan berupa kalkulator modular dan RSA mainan untuk memahami dasar enkripsi teks kode pengiriman pendek (`src/rsa_modular.py`).

Seluruh data yang digunakan bersifat sintetis dan dirancang terpisah dari contoh pada modul maupun templat repositori.

---

## 2. Model Matematis dan Asumsi

Studi kasus utama dimodelkan sebagai graf berbobot tak berarah G = (V, E) dengan 7 simpul (|V| = 7) yang merepresentasikan titik gudang/hub dan 10 sisi (|E| = 10) yang merepresentasikan jalur pengiriman dua arah. Bobot setiap sisi menyatakan **biaya pengiriman dalam satuan ribu rupiah**.

### Tabel 1. Daftar Simpul Gudang dan Hub pada Studi Kasus W2

| Simpul | Nama Titik Gudang | Peran Operasional (Sintetis) |
| :---: | :--- | :--- |
| A | Gudang Pusat | Titik awal pengiriman (sumber utama algoritma Dijkstra) |
| B | Hub Utara | Titik transit menuju jalur barat dan pusat |
| C | Hub Timur | Titik transit berbiaya rendah dari Gudang Pusat |
| D | Gudang Barat | Penghubung jalur utara menuju cabang selatan dan barat |
| E | Hub Selatan | Penyalur antara Hub Timur, Gudang Barat, dan Cabang 1 |
| F | Gudang Cabang 1 | Titik distribusi akhir sisi selatan |
| G | Gudang Cabang 2 | Titik distribusi akhir terjauh dari Gudang Pusat |

### Tabel 2. Daftar Sisi dan Bobot Biaya Pengiriman (Satuan: Ribu Rupiah)

| No. | Sisi | Bobot | No. | Sisi | Bobot |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | A – B | 4 | 6 | C – F | 10 |
| 2 | A – C | 2 | 7 | D – E | 2 |
| 3 | B – C | 1 | 8 | D – G | 6 |
| 4 | B – D | 5 | 9 | E – F | 2 |
| 5 | C – E | 8 | 10 | F – G | 3 |

**Asumsi pemodelan:**
- Biaya pengiriman bersifat simetris untuk kedua arah pada setiap sisi.
- Seluruh bobot bernilai positif (non-negatif).
- Tidak ada batasan kapasitas muatan kendaraan, jadwal jam kerja, atau biaya bongkar muat di simpul transit.
- Jaringan berada dalam kondisi operasional normal tanpa kemacetan.

---

## 3. Metode dan Algoritma

### 3.1 Algoritma Dijkstra untuk W2 (Rute Termurah)

Algoritma Dijkstra dipilih karena studi kasus menuntut pencarian *jalur berbiaya minimum dari satu titik asal (A) ke seluruh titik tujuan* dengan semua bobot bernilai non-negatif (Rosen, 2019). Berbeda dengan Kruskal atau Prim yang membentuk pohon merentang minimum (*Minimum Spanning Tree*) untuk meminimalkan total panjang seluruh jaringan penghubung, Dijkstra memfokuskan optimasi pada biaya kumulatif dari satu gudang sumber ke masing-masing tujuan.

Langkah baku algoritma Dijkstra:
1. **Inisialisasi:** tetapkan biaya ke simpul asal `A` sebesar `0` dan seluruh simpul lain sebesar $\infty$; tandai semua simpul belum dikunjungi.
2. **Pemilihan simpul:** ambil simpul `u` yang belum dikunjungi dengan estimasi biaya sementara paling kecil, lalu tandai `u` sebagai dikunjungi (final).
3. **Relaksasi sisi:** untuk setiap tetangga `v` dari `u` yang belum dikunjungi, hitung `biaya_baru = jarak[u] + bobot(u, v)`. Jika `biaya_baru < jarak[v]`, perbarui `jarak[v]` dan catat `sebelumnya[v] = u`.
4. **Pengulangan:** ulangi langkah 2 dan 3 sampai seluruh simpul terjangkau telah dikunjungi.

### 3.2 Pohon Biner (W1) dan RSA Mainan (P1)

Modul **W1** menggunakan struktur *Binary Search Tree* (BST) berbasis kode numerik rak barang dengan 11 simpul. Konvensi tinggi pohon dihitung berdasarkan jumlah sisi terpanjang dari akar ke daun sehingga pohon kosong memiliki tinggi `-1` dan satu simpul akar memiliki tinggi `0`. Traversal dilakukan secara *preorder*, *inorder* (menghasilkan kode rak terurut naik), dan *postorder* (Cormen et al., 2022).

Modul **P1** menerapkan algoritma Euclid untuk menghitung $\gcd(a, b)$ serta *Extended Euclidean Algorithm* untuk mencari invers modular $d \equiv e^{-1} \pmod{\phi(n)}$. Pembangkitan kunci menggunakan dua bilangan prima kecil $p = 61$ dan $q = 53$ sehingga diperoleh $n = 3233$ dan $\phi(n) = 3120$. Enkripsi dan dekripsi karakter pendek dihitung dengan eksponensiasi modular $c = m^e \bmod n$ dan $m = c^d \bmod n$ (Rosen, 2019).

---

## 4. Implementasi dan Pengujian Otomatis

Seluruh program ditulis dengan Python 3.8+ hanya menggunakan pustaka standar (`heapq`, `typing`, dan `unittest`) sehingga `requirements.txt` tidak memerlukan pustaka pihak ketiga. Struktur repositori mengikuti templat resmi UAS dengan pemisahan kode sumber di `src/` dan uji otomatis di `tests/`.

### Tabel 3. Ringkasan Modul Implementasi dan Cakupan Pengujian Otomatis

| Kode | Berkas Kode | Berkas Uji | Cakupan Pengujian dan Kasus Batas |
| :--- | :--- | :--- | :--- |
| **W1** | `src/pohon_biner.py` | `tests/test_pohon_biner.py` | Pohon kosong (tinggi -1), 1 simpul (tinggi 0), 11 simpul (tinggi 3), urutan preorder/inorder/postorder, pembaruan label kode ganda. |
| **W2** | `src/graf_gudang.py` | `tests/test_graf_gudang.py` | Jumlah simpul/sisi (7 simpul, 10 sisi), kecocokan biaya dan jalur Dijkstra dari A, simpul tak terjangkau (graf tak terhubung), penolakan bobot negatif, simpul asal tidak ada, asal = tujuan. |
| **P1** | `src/rsa_modular.py` | `tests/test_rsa_modular.py` | GCD positif/nol/negatif, invers modular valid dan gagal ($\gcd \neq 1$), siklus enkripsi-dekripsi teks utuh, penolakan non-prima dan modulus terlalu kecil. |

Pengujian dijalankan dari direktori utama repositori melalui perintah:

```bash
python -m unittest discover -s tests -v
```

Selain itu, alur kerja *GitHub Actions* dikonfigurasi agar seluruh `unittest` dieksekusi otomatis terlebih dahulu; skrip `src/graf_gudang.py` hanya dijalankan apabila semua pengujian lolos.

---

## 5. Hasil

### 5.1 Tabel Iterasi Hitung Tangan Algoritma Dijkstra (W2)

Tabel 4 menyajikan hasil hitung tangan algoritma Dijkstra dari simpul asal `A`. Format `biaya (asal)` menunjukkan estimasi biaya minimum sementara beserta simpul pendahulu, sedangkan tanda kurung siku `[...]` menandai simpul telah final (dikunjungi).

### Tabel 4. Tabel Iterasi Hitung Tangan Dijkstra dari Gudang Pusat (A)

| Iter | Dipilih | A | B | C | D | E | F | G |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | - | 0 (-) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) |
| 1 | A | [0 (-)] | 4 (A) | 2 (A) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) | $\infty$ (-) |
| 2 | C | [0 (-)] | 3 (C) | [2 (A)] | $\infty$ (-) | 10 (C) | 12 (C) | $\infty$ (-) |
| 3 | B | [0 (-)] | [3 (C)] | [2 (A)] | 8 (B) | 10 (C) | 12 (C) | $\infty$ (-) |
| 4 | D | [0 (-)] | [3 (C)] | [2 (A)] | [8 (B)] | 10 (C) | 12 (C) | 14 (D) |
| 5 | E | [0 (-)] | [3 (C)] | [2 (A)] | [8 (B)] | [10 (C)] | 12 (C) | 14 (D) |
| 6 | F | [0 (-)] | [3 (C)] | [2 (A)] | [8 (B)] | [10 (C)] | [12 (C)] | 14 (D) |
| 7 | G | [0 (-)] | [3 (C)] | [2 (A)] | [8 (B)] | [10 (C)] | [12 (C)] | [14 (D)] |

### 5.2 Kesesuaian Keluaran Program W2

Keluaran langsung dari eksekusi `python src/graf_gudang.py` menunjukkan urutan pemilihan simpul `A, C, B, D, E, F, G` serta biaya dan rute akhir yang identik dengan Tabel 4:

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

### 5.3 Ringkasan Hasil W1 dan P1

- **W1 (`src/pohon_biner.py`):** penyisipan 11 simpul kode rak menghasilkan pohon biner dengan tinggi `3` dan traversal *inorder* terurut menaik mulai dari `8:Karung Beras` hingga `95:Ikan Beku`.
- **P1 (`src/rsa_modular.py`):** pengujian `gcd_euclidean(252, 105)` menghasilkan `21`, `invers_modular(7, 26)` menghasilkan `15` karena $(7 \times 15) \bmod 26 = 1$, dan pasangan kunci RSA mainan $(e = 17, d = 2753, n = 3233)$ berhasil mengenkripsi serta mendekripsi teks pendek `GUDANG-A1` kembali utuh.

---

## 6. Analisis Kedalaman Studi Kasus

### 6.1 Tafsir Operasional (Tingkat 2)

Hasil algoritma menunjukkan bahwa rute langsung `A – B` (biaya 4) ternyata **bukan** opsi termurah untuk mencapai Hub Utara (`B`). Pengiriman melalui Hub Timur (`A -> C -> B`) hanya membutuhkan biaya `2 + 1 = 3` (hemat 1 ribu rupiah per pengiriman atau 25%). Untuk pengiriman jarak terjauh ke Gudang Cabang 2 (`G`), rute termurah adalah `A -> C -> B -> D -> G` dengan total biaya **14 ribu rupiah**, lebih murah 1 ribu rupiah dibanding rute alternatif selatan `A -> C -> F -> G` (biaya 15).

### 6.2 Analisis Sensitivitas (Tingkat 3)

Untuk menguji ketahanan jaringan terhadap perubahan kondisi lapangan, dilakukan simulasi perubahan satu data pada graf (*what-if analysis*) sebagaimana dirangkum pada Tabel 5.

### Tabel 5. Hasil Uji Sensitivitas Perubahan Satu Sisi pada Jaringan Gudang

| Skenario Perubahan | Dampak pada Jalur A → Tujuan | Biaya Awal | Biaya Baru | Selisih & Makna |
| :--- | :--- | :---: | :---: | :--- |
| Jalur transit **B–C** putus (dihapus) | Jalur ke `B` berpindah ke `A -> B`; ke `D` menjadi `A -> B -> D`; ke `G` menjadi `A -> B -> D -> G` | B: 3, D: 8, G: 14 | B: 4, D: 9, G: 15 | **+1 (+7,1% untuk G)**. Jalur B–C sangat menentukan penghematan ke wilayah barat dan utara. |
| Jalur utama **B–D** putus (dihapus) | Jalur ke `D` memutar lewat selatan (`A -> C -> E -> D`); ke `G` berpindah ke `A -> C -> F -> G` | D: 8, G: 14 | D: 12, G: 15 | **D: +4 (+50%), G: +1**. Putusnya B–D membuat distribusi ke D melonjak tajam. |
| Biaya **F–G** turun dari 3 menjadi 1 | Jalur ke `G` berpindah dari utara ke selatan (`A -> C -> F -> G`) | G: 14 | G: 13 | **−1 (−7,1%)**. Menjadi batas titik balik perpindahan rute distribusi ke Cabang 2. |
| Simpul baru **H** tanpa sisi (terisolasi) | Tidak ada jalur dari `A` ke `H` | — | $\infty$ | **Tak terjangkau**. Program menampilkan `inf` dan daftar jalur kosong tanpa galat. |

**Perbandingan alternatif algoritma:** apabila tujuan manajemen bukan mencari biaya termurah dari Gudang Pusat ke satu cabang, melainkan membangun *seluruh infrastruktur penghubung antar-7 gudang* dengan biaya total minimum, algoritma MST (Kruskal atau Prim) lebih tepat. Sebaliknya, Dijkstra tetap lebih unggul untuk kasus operasional pengiriman harian dari satu gudang pusat.

### 6.3 Analisis Kritis, Asumsi, dan Keterbatasan (Tingkat 4)

- **Keterbatasan model bobot tunggal:** bobot graf saat ini hanya merepresentasikan satu dimensi biaya pengiriman dalam ribu rupiah. Variabel operasional nyata seperti kapasitas truk, waktu tempuh, risiko keterlambatan, dan batasan muatan tidak dimodelkan, sehingga jalur terpendek bisa saja melebihi kapasitas transit Hub Timur (`C`).
- **Ketergantungan pada bobot non-negatif:** Dijkstra tidak valid apabila terdapat bobot negatif (misalnya potongan/subsidi balik yang menyebabkan total jalur menjadi negatif). Untuk menangani skenario tersebut, diperlukan algoritma lain seperti Bellman-Ford; program ini sudah memvalidasi dan menolak bobot negatif dengan `ValueError`.
- **Keterbatasan struktur W1:** pohon biner *unbalanced* pada `pohon_biner.py` bergantung pada urutan penyisipan kode rak. Jika kode rak dimasukkan secara berurutan menaik, pohon akan miring kanan sehingga tinggi pohon mendekati $n - 1$. Pengembangan lanjutan dapat menerapkan penyeimbangan otomatis (misalnya AVL Tree).
- **Keterbatasan keamanan P1:** RSA mainan dengan prima kecil ($p=61, q=53, n=3233$) hanya layak untuk sarana belajar Matematika Diskrit, bukan untuk sistem keamanan nyata karena nilai $n$ dapat difaktorkan dalam sekejap. Selain itu, enkripsi per karakter tidak memiliki skema *padding* acak sehingga rentan terhadap analisis frekuensi.

---

## 7. Kesimpulan

Proyek portofolio Jalur A ini berhasil mengintegrasikan konsep pohon biner (W1), algoritma Dijkstra untuk optimasi rute pengiriman antargudang (W2), dan kalkulator modular beserta RSA mainan (P1) dalam repositori Python yang teruji otomatis. Pada jaringan 7 gudang dan 10 jalur sintetis, rute termurah dari Gudang Pusat (A) ke seluruh titik tujuan berhasil dihitung dan tabel iterasi program cocok sepenuhnya dengan hitung tangan, dengan biaya ke Gudang Cabang 2 (G) sebesar 14 ribu rupiah melalui jalur `A -> C -> B -> D -> G`. Uji sensitivitas menunjukkan jaringan cukup peka terhadap gangguan pada sisi `B–C` dan `B–D`, sementara analisis kritis menegaskan pentingnya mempertimbangkan kapasitas jalur, penyeimbangan pohon biner, dan ukuran kunci pada implementasi dunia nyata.

---

## Daftar Pustaka

1. Rosen, K. H. (2019). *Discrete Mathematics and Its Applications* (8th ed.). New York: McGraw-Hill Education.
2. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). Cambridge, MA: MIT Press.
