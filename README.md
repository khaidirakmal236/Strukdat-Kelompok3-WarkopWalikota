# Strukdat-Kelompok3-WarkopWalikota

Proyek Akhir Mata Kuliah **Struktur Data (Python OOP)** — Sistem Kasir & Manajemen
Antrean Dapur berbasis terminal (CLI) untuk **Warkop Walikota**.

Seluruh Abstract Data Type (ADT) dibangun manual dari nol: tidak ada baris `import`,
tidak ada `sorted()` / `.sort()`, tidak ada `dict`, `set()`, `collections.deque`,
`queue.Queue`, maupun `list.pop(0)`. Semua perpindahan pointer dirancang sendiri.

---

## Identitas Kelompok

**Kelompok 3** — Program Studi Sistem Informasi, UIN Datokarama Palu

| No | Nama Lengkap | NIM | Nama Panggilan (prefix kode) |
|----|--------------|-----|------------------------------|
| 1 | Nia Nurmila | 246270003 | `nia` |
| 2 | Suci Ramadani | 246270009 | `suci` |
| 3 | Aisyah Nazhifah | 246270023 | `aisyah` |
| 4 | Moh. Khaidir Akmal | 246270012 | `khaidir` |

---

## Spesifikasi Varian Wajib Kelompok 3

| Komponen | Varian yang Diterapkan |
|----------|------------------------|
| Modul 1 — Linked List Menu | **Circular Singly Linked List** (pointer `next` node terakhir menunjuk kembali ke `head`) |
| Modul 2 — Antrean Queue Dapur | **Jalur VIP**: pelanggan dengan total belanja **> Rp 50.000** otomatis masuk antrean paling depan |
| Modul 4 — Algoritma Sorting | **Insertion Sort** manual: menu urut **Nama Alfabetis A–Z** & laporan urut **Omzet Terbesar** |

---

## Tabel Pembagian Tugas (Tim 4 Anggota)

Dokumen tugas mengatur skema 2 dan 3 anggota. Karena kelompok ini beranggotakan
**4 orang**, beban dibagi **satu modul penuh per anggota** sehingga Modul 3 Bagian A
(Stack) dan Bagian B (DLL) dipegang utuh oleh satu orang.

| Anggota | Modul | Tanggung Jawab Teknis | Class & Method yang Dibuat |
|---------|-------|------------------------|-----------------------------|
| **Nia Nurmila** | **Modul 1** | Katalog menu & stok via Circular Singly Linked List: penyimpanan node, pencarian node, tampilan katalog, pengurangan stok real-time | `NiaNodeMenu`, `NiaKatalogMenu` — `nia_tambah_menu()`, `nia_cari_menu()`, `nia_hitung_node()`, `nia_ambil_semua_node()`, `nia_tampilkan_katalog()`, `nia_kurangi_stok()`, `nia_kembalikan_stok()` |
| **Suci Ramadani** | **Modul 2** | Antrean dapur via Priority Queue manual dengan pointer `head` & `tail`, penerapan jalur VIP > Rp 50.000 | `SuciNodePesanan`, `SuciAntreanDapur` — `suci_enqueue()`, `suci_dequeue()`, `suci_peek()`, `suci_antrean_kosong()`, `suci_tampilkan_antrean()` |
| **Aisyah Nazhifah** | **Modul 3 (A + B)** | Stack manual untuk fitur Undo item salah input, dan Doubly Linked List untuk riwayat struk lunas navigasi maju/mundur | `AisyahNodeStack`, `AisyahStackUndo`, `AisyahNodeStruk`, `AisyahRiwayatStruk` — `aisyah_push()`, `aisyah_pop()`, `aisyah_lihat_top()`, `aisyah_tambah_struk()`, `aisyah_maju()`, `aisyah_mundur()`, `aisyah_cetak_struk()`, `aisyah_tampilkan_semua()` |
| **Moh. Khaidir Akmal** | **Modul 4** | Insertion Sort manual (menu A–Z & omzet terbesar), rekap penutupan kasir, dan File I/O laporan | `KhaidirLaporanWarkop` — `khaidir_insertion_sort_menu_az()`, `khaidir_insertion_sort_omzet()`, `khaidir_bandingkan_teks()`, `khaidir_catat_transaksi()`, `khaidir_tutup_kasir()`, `khaidir_format_rupiah()` |

---

## Data Master Menu Awal

Diinisialisasi ke Circular Linked List saat program dijalankan, sesuai urutan input
berikut (sengaja tidak urut agar efek Insertion Sort terlihat jelas):

| Kode | Nama Menu | Kategori | Harga | Stok Awal |
|------|-----------|----------|-------|-----------|
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 porsi |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 porsi |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

---

## Cara Menjalankan

```bash
python main.py
```

Tidak membutuhkan instalasi package apa pun. Output laporan otomatis tersimpan
sebagai `laporan_warkop_walikota.txt` ketika opsi **7 — TUTUP KASIR** dipilih.

---

## Struktur Menu Program

```
1. Tampilkan Katalog Menu          -> Modul 1 (Nia)
2. Transaksi Baru / Kasir          -> Modul 1 + 3A (Nia & Aisyah)
3. Lihat Antrean Dapur             -> Modul 2 (Suci)
4. Proses Pesanan Dapur (Dequeue)  -> Modul 2 (Suci)
5. Riwayat Struk Maju/Mundur       -> Modul 3B (Aisyah)
6. Urutkan Menu Nama A-Z           -> Modul 4 (Khaidir)
7. TUTUP KASIR & Simpan Laporan    -> Modul 4 (Khaidir)
0. Keluar Program
```

Di dalam menu **2 (Transaksi Baru)** tersedia perintah:
`U` = Undo item terakhir (pop dari Stack) · `S` = Selesai & Bayar · `B` = Batal transaksi

---

## Kepatuhan Batasan Teknis

- [x] Tidak ada satu pun baris `import` pada seluruh program
- [x] Sorting ditulis manual (Insertion Sort), tanpa `sorted()` maupun `list.sort()`
- [x] Tidak memakai `dict {}`, `set()`, `collections.deque`, `queue.Queue`, `list.pop(0)`
- [x] Seluruh nama class & method diawali nama panggilan pembuatnya
- [x] Komentar pembagian modul tercantum di bagian paling atas `main.py`
- [x] Queue menggunakan pointer `head` & `tail` buatan sendiri
- [x] Stack menggunakan pointer `top` buatan sendiri
- [x] Doubly Linked List menggunakan pointer `prev` & `next` buatan sendiri
- [x] Circular Linked List: node terakhir menunjuk kembali ke `head`
