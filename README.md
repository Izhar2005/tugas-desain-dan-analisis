# README — analisis.py 🔧


## Cara kerja (ringkas) 
- Data input: daftar `items` bertipe (nama, berat, nilai) dan variabel `capacity` (kapasitas maksimal).
- Program membuat tabel DP dua dimensi `DP[i][w]` berukuran `(n+1) x (capacity+1)` di mana `DP[i][w]` menyimpan nilai maksimum yang dapat dicapai menggunakan `i` item dengan kapasitas `w`.
- Pengisian tabel: untuk setiap item, pilih antara memasukkan atau tidak memasukkan item tersebut ke dalam knapsack.
- Backtracking: setelah tabel terisi, program menelusuri kembali tabel untuk menentukan item yang dipilih.

**Kompleksitas:** waktu O(n * capacity), memori O(n * capacity).

---

## Format input & cara menyesuaikan 
- `items` adalah daftar tuple: `("Nama", berat_int, nilai_int)`.
- `capacity` adalah bilangan bulat positif.

Untuk mengubah input, edit daftar `items` atau nilai `capacity` di bagian atas `analisis.py`.

---

## Cara menjalankan 
Jalankan di terminal dari folder proyek:

```bash
python analisis.py
```

---

## Contoh output (hasil yang muncul saat menjalankan file saat ini) 
```
Nilai Maksimum: 470
Item Terpilih:
GPS Navigator
Radar Laut
Kompas Magnetik
Life Jacket
EPIRB
Lampu Navigasi
Peta Laut Digital
Total Berat: 50
```

Penjelasan output:
- **Nilai Maksimum:** total nilai maksimum yang bisa dicapai (470).
- **Item Terpilih:** daftar nama barang yang dipilih oleh algoritma (dinyatakan satu per baris).
- **Total Berat:** jumlah berat barang terpilih (di contoh = 50, sama dengan kapasitas).

---

## Catatan & pengembangan lebih lanjut 
- Untuk melihat detail (berat & nilai tiap item) tambahkan print pada bagian keluaran.
- Bisa dikembangkan untuk menerima input dari berkas CSV atau argumen baris perintah agar fleksibel.
- Jika dataset sangat besar dan `capacity` juga besar, pertimbangkan pendekatan optimasi memori (mis. DP 1D) atau algoritma heuristik jika diperlukan.

---

## Lisensi & Pengarang
Silakan sesuaikan README ini sesuai kebutuhan proyek Anda.

---
