# SCRIPT VIDEO PRESENTASI ESTAFET — KELOMPOK 3 (DURASI 5–7 MENIT)

**Format:** rekaman Zoom / Google Meet, **seluruh anggota wajib on-cam**,
satu orang share screen bergantian (atau satu layar tetap sambil pemiliknya bicara).

**Struktur wajib:**
- Menit **00:00 – 04:30** → demo program + bedah pergeseran pointer per modul
- Menit **04:30 – 07:00** → tantangan live-edit silang di depan kamera

> Teks di bawah boleh diubah dengan bahasa sendiri. Yang penting **istilah
> teknisnya tetap disebut**: `head`, `tail`, `next`, `prev`, `top`, geser, sisip.

---

## PERSIAPAN SEBELUM REKAM (5 menit, jangan dilewat)

1. Buka terminal di folder repo, pastikan `python main.py` jalan mulus
2. Buka `main.py` di editor, **perbesar font ke ukuran 16–18** supaya terbaca di video
3. Siapkan dua jendela: editor kode + terminal, atur berdampingan
4. Reset program (jangan rekam dari state lama) — tutup dan jalankan ulang
5. Tes mic semua orang, matikan notifikasi HP/laptop
6. Satu orang jadi **timekeeper**, pegang stopwatch, kasih kode tangan di menit 04:30

---

# BAGIAN 1 — BEDAH POINTER & DEMO (00:00 – 04:30)

## 00:00 – 00:25 · PEMBUKA — Khaidir (ketua)

> "Assalamualaikum warahmatullahi wabarakatuh. Kami dari **Kelompok 3** mata
> kuliah Struktur Data, dengan anggota Nia Nurmila, Suci Ramadani, Aisyah
> Nazhifah, dan saya Moh. Khaidir Akmal.
>
> Kami membangun sistem kasir dan antrean dapur **Warkop Walikota** berbasis CLI
> dengan Python OOP murni — tanpa satu pun baris `import`, tanpa `sorted()`
> maupun `.sort()`, dan tanpa `dict`, `set`, atau `deque`. Seluruh ADT kami
> rancang manual dari nol.
>
> Varian wajib Kelompok 3 ada tiga: **Circular Singly Linked List** untuk katalog
> menu, **jalur VIP di atas Rp 50.000** untuk antrean dapur, dan **Insertion
> Sort** manual untuk pengurutan. Kami mulai dari Modul 1, dibawakan Nia."

---

## 00:25 – 01:25 · MODUL 1 — NIA NURMILA
### Circular Singly Linked List

**Yang dilakukan di layar:** jalankan `python main.py` → pilih `1`

> "Saya Nia, memegang Modul 1, katalog menu berbasis **Circular Singly Linked
> List**. Empat data master menu saya masukkan ke node saat program dijalankan.
>
> *(tunjuk output baris terakhir katalog)* Perhatikan baris ini: **node terakhir
> menunjuk kembali ke head**, yaitu Kopi Susu Gula Aren. Jadi rantainya melingkar,
> tidak pernah berakhir di `None`."

**Buka editor → scroll ke `nia_tambah_menu()`, tunjuk baris per baris:**

> "Ini pergeseran pointernya. Kalau list masih kosong, `nia_head` saya isi node
> baru, lalu `node_baru.nia_next` saya arahkan ke **dirinya sendiri** — satu node
> sendirian pun tetap melingkar.
>
> Kalau sudah ada isinya, saya jalankan pointer `node_akhir` sampai
> `node_akhir.nia_next == self.nia_head`. Perhatikan syaratnya: **bukan
> `!= None`**, tapi dibandingkan dengan `head`. Inilah pembeda Circular dari
> Singly Linked List biasa.
>
> Setelah ketemu node terakhir, dua pointer bergeser: `node_akhir.nia_next`
> diarahkan ke node baru, lalu `node_baru.nia_next` dikembalikan ke `head` untuk
> **menutup lingkaran**."

**Kembali ke terminal → pilih `2`, nama `Budi`, kode `104`, jumlah `2`**

> "Dan ini pengurangan stok real-time. `nia_kurangi_stok` tidak menyalin data,
> tapi mengubah langsung field `nia_stok` pada node aslinya. Stok Kopi Susu turun
> dari 10 ke 8 saat itu juga. Lanjut ke Suci untuk antrean dapurnya."

---

## 01:25 – 02:25 · MODUL 2 — SUCI RAMADANI
### Priority Queue dengan Jalur VIP

**Lanjutkan transaksi Budi:** kode `107`, jumlah `3`, lalu `S` → total Rp 84.000

> "Saya Suci, memegang Modul 2, antrean dapur berbasis Queue manual dengan dua
> pointer: `suci_head` untuk yang sedang dimasak, dan `suci_tail` untuk yang
> paling belakang.
>
> *(tunjuk output)* Total belanja Budi Rp 84.000, di atas ambang Rp 50.000, jadi
> dia langsung mendapat **jalur VIP** dan disisipkan di antrean paling depan."

**Buat transaksi kedua:** `2` → `Ani` → kode `102` → jumlah `1` → `S` (Rp 12.000)
**Lalu pilih `3` untuk menampilkan antrean**

> "Ani hanya belanja Rp 12.000, jadi masuk jalur reguler di belakang, dan dia
> sekarang menempati posisi `tail`."

**Buka editor → `suci_enqueue()`:**

> "Ini bedah pointernya. Untuk VIP, saya jalankan dua baris:
> `node_baru.suci_next = self.suci_head` — node baru menggandeng seluruh barisan
> lama; lalu `self.suci_head = node_baru` — head bergeser ke node baru.
> Perhatikan **`tail` tidak saya sentuh sama sekali**, karena ujung belakang
> tidak berubah.
>
> Untuk reguler kebalikannya: `self.suci_tail.suci_next = node_baru` menyambung
> dari belakang, lalu `self.suci_tail = node_baru` menggeser tail."

**Tunjuk `suci_dequeue()`:**

> "Saat dapur selesai memasak, `head` maju satu langkah ke `suci_next`. Dan baris
> ini penting: kalau setelah bergeser `head` menjadi `None`, berarti antrean
> habis, maka `tail` juga wajib saya kosongkan — kalau tidak, `tail` akan
> menunjuk node hantu yang sudah keluar. Lanjut ke Aisyah."

---

## 02:25 – 03:25 · MODUL 3 — AISYAH NAZHIFAH
### Stack Undo + Doubly Linked List Riwayat Struk

**Buat transaksi baru:** `2` → `Rina` → kode `101` → jumlah `2` → lalu ketik `U`

> "Saya Aisyah, memegang Modul 3. Bagian A fitur **Undo** memakai Stack manual.
> Setiap item yang diinput kasir juga saya `push` ke stack. Barusan kasir salah
> input Jalangkote, saya tekan `U`, dan item paling atas di-`pop` keluar —
> stoknya langsung dikembalikan ke katalog milik Nia."

**Buka editor → `aisyah_push()` dan `aisyah_pop()`:**

> "Pointernya cuma satu: `aisyah_top`. Saat `push`,
> `node_baru.aisyah_next = self.aisyah_top` dulu — node baru menggandeng top lama
> — **baru** `self.aisyah_top = node_baru`. Urutan dua baris ini **tidak boleh
> dibalik**; kalau top diubah duluan, alamat isi stack hilang semua.
>
> Saat `pop`, top saya simpan sementara, lalu top turun ke `aisyah_next`, dan
> hubungan node yang terangkat saya putuskan jadi `None`. Ini LIFO murni, cocok
> karena pembatalan selalu mengenai item paling terakhir."

**Selesaikan transaksi** (`107` → `1` → `S`), lalu pilih `5` → tekan `P` → `N`

> "Bagian B, riwayat struk lunas saya simpan di **Doubly Linked List**. Setiap
> node punya dua pointer: `aisyah_prev` dan `aisyah_next`.
>
> *(tunjuk baris `prev -> #1 | next -> None` di struk)* Jadi kursor bisa mundur
> lewat `prev` dan maju lewat `next`, keduanya O(1) — tidak perlu traversal ulang
> dari head seperti kalau pakai Singly Linked List.
>
> Saat menambah struk, empat pointer bekerja: `node_baru.aisyah_prev` diarahkan
> ke tail lama, `tail.aisyah_next` diarahkan ke node baru, lalu `tail` bergeser.
> Dua penyambungan ini harus sepasang, kalau hanya satu yang diisi navigasi
> mundurnya putus. Terakhir, Khaidir untuk sorting dan laporan."

---

## 03:25 – 04:30 · MODUL 4 — MOH. KHAIDIR AKMAL
### Insertion Sort Manual + File I/O

**Pilih `1` (urutan asli), lalu pilih `6` (hasil sorting)**

> "Saya Khaidir, memegang Modul 4. Varian kami **Insertion Sort**, menu diurutkan
> nama alfabetis A–Z dan laporan diurutkan dari omzet terbesar.
>
> *(bandingkan dua output)* Urutan asli di Linked List: Kopi, Es Teh, Pisang,
> Jalangkote. Setelah Insertion Sort: Es Teh, Jalangkote, Kopi, Pisang. Dan
> penting — **urutan node asli di Linked List tidak berubah**, karena sorting
> bekerja pada array sementara berisi referensi node hasil traversal."

**Buka editor → `khaidir_insertion_sort_menu_az()`:**

> "Mekanismenya: elemen ke-`i` saya simpan sebagai `kunci`, lalu selama elemen di
> kiri lebih besar, saya jalankan `data[j + 1] = data[j]` — ini **penggeseran ke
> kanan**, bukan swap, karena `kunci` sudah aman di variabel terpisah. Begitu
> loop berhenti, `kunci` saya **sisipkan** di celah `data[j + 1]`.
>
> Perbandingan namanya juga manual, huruf demi huruf pakai `ord()`, karena kami
> dilarang memakai fungsi instan. Dan tanda pembanding inilah yang menentukan
> arah: `> 0` menghasilkan Ascending A–Z."

**Pilih `7` TUTUP KASIR, lalu buka file `laporan_warkop_walikota.txt`**

> "Saat kasir ditutup, Insertion Sort yang sama dipakai lagi dengan pembanding
> dibalik menjadi `<` untuk mengurutkan transaksi dari **omzet terbesar**, lalu
> seluruh rekap ditulis ke `laporan_warkop_walikota.txt` memakai `open()` —
> fungsi built-in, bukan library, jadi tetap tanpa `import`."

---

# BAGIAN 2 — TANTANGAN LIVE-EDIT SILANG (04:30 – 07:00)

**Aturan:** setiap anggota melakukan **1 modifikasi pada modul milik rekannya**,
lalu **menjalankan ulang program** untuk membuktikan perubahannya.
Rantai silangnya: Nia → modul Khaidir → modul Suci → modul Aisyah → modul Nia.

> **Tips teknis:** sebelum rekam, catat **nomor baris** tiap target edit supaya di
> kamera langsung `Ctrl+G` / scroll ke baris itu, tidak perlu mencari-cari.

---

## 04:30 – 05:05 · NIA mengedit MODUL 4 (milik Khaidir)
**Target:** membalik arah sorting menu dari **A–Z** menjadi **Z–A**

Cari di `khaidir_insertion_sort_menu_az()`:
```python
while j >= 0 and self.khaidir_bandingkan_teks(data[j].nia_nama, kunci.nia_nama) > 0:
```
Ubah menjadi:
```python
while j >= 0 and self.khaidir_bandingkan_teks(data[j].nia_nama, kunci.nia_nama) < 0:
```

> "Saya akan mengubah modul sorting milik Khaidir. Satu karakter saja: tanda
> `> 0` saya balik jadi `< 0`. Dengan begitu yang digeser ke kanan bukan lagi
> elemen yang lebih besar, melainkan yang lebih kecil, sehingga hasilnya menjadi
> **Descending Z–A**."

**Jalankan ulang → pilih `6`** → hasil: Pisang, Kopi, Jalangkote, Es Teh ✅

---

## 05:05 – 05:40 · KHAIDIR mengedit MODUL 2 (milik Suci)
**Target:** menurunkan ambang jalur VIP dari Rp 50.000 menjadi Rp 30.000

Cari di `class SuciAntreanDapur`:
```python
    AMBANG_VIP = 50000
```
Ubah menjadi:
```python
    AMBANG_VIP = 30000
```

> "Saya mengubah syarat prioritas antrean milik Suci. Ambang VIP saya turunkan
> dari Rp 50.000 menjadi Rp 30.000, jadi pelanggan yang tadinya reguler sekarang
> ikut memotong barisan."

**Jalankan ulang → `2` → nama bebas → kode `104` → jumlah `3` (Rp 45.000) → `S`**
→ sekarang muncul **JALUR VIP** padahal sebelumnya reguler ✅

---

## 05:40 – 06:15 · SUCI mengedit MODUL 3 (milik Aisyah)
**Target:** membalik arah penyimpanan riwayat struk — struk terbaru masuk di `head`

Cari di `aisyah_tambah_struk()`:
```python
            node_baru.aisyah_prev = self.aisyah_tail
            self.aisyah_tail.aisyah_next = node_baru
            self.aisyah_tail = node_baru
```
Ubah menjadi:
```python
            node_baru.aisyah_next = self.aisyah_head
            self.aisyah_head.aisyah_prev = node_baru
            self.aisyah_head = node_baru
```

> "Saya mengubah Doubly Linked List riwayat struk milik Aisyah. Semula struk baru
> disambung di `tail`; sekarang saya balik arah pointernya — `aisyah_next` node
> baru diarahkan ke `head` lama, `prev` head lama diarahkan ke node baru, lalu
> `head` yang bergeser. Hasilnya riwayat jadi terbalik: struk terbaru tampil
> paling awal."

**Jalankan ulang → buat 2 transaksi → pilih `5`**
→ rantai riwayat berubah dari `#1 <-> #2` menjadi `#2 <-> #1` ✅

---

## 06:15 – 06:50 · AISYAH mengedit MODUL 1 (milik Nia)
**Target:** membuktikan list benar-benar melingkar dengan menelusuri **dua putaran**

Cari di `nia_tampilkan_katalog()`:
```python
        node_jalan = self.nia_head
        while True:
```
Ubah menjadi (tambahkan pencacah):
```python
        node_jalan = self.nia_head
        putaran = 0
        batas = self.nia_hitung_node() * 2
        while putaran < batas:
            putaran = putaran + 1
```
lalu **hapus / beri komentar** baris penghenti di bawahnya:
```python
            # if node_jalan == self.nia_head:
            #     break
```

> "Saya mengedit modul Circular Linked List milik Nia untuk membuktikan bahwa
> rantainya benar-benar melingkar. Saya ganti kondisi berhentinya dengan
> pencacah dua kali jumlah node, dan saya nonaktifkan pengecekan kembali ke
> `head`. Kalau list ini bukan circular, traversal pasti berhenti di `None` —
> tapi lihat, keempat menu justru tercetak **dua kali berturut-turut**, karena
> pointer `next` node terakhir memang kembali ke `head`."

**Jalankan ulang → pilih `1`** → 8 baris menu (4 menu × 2 putaran) ✅

---

## 06:50 – 07:00 · PENUTUP — Khaidir

> "Demikian presentasi Kelompok 3. Seluruh modifikasi silang tadi sudah kami
> kembalikan ke kondisi semula pada repositori final. Terima kasih,
> wassalamualaikum warahmatullahi wabarakatuh."

---

# ⚠️ CHECKLIST SETELAH REKAMAN

- [ ] **Kembalikan 4 modifikasi live-edit ke kondisi semula** (`git checkout main.py`
      kalau belum di-commit, atau edit balik manual), lalu push versi bersih
- [ ] Durasi video **5–7 menit** (cek, jangan 7:30)
- [ ] Keempat wajah terlihat on-cam sepanjang video
- [ ] Setiap anggota terdengar membedah pointer modulnya sendiri
- [ ] Setiap anggota terlihat mengedit modul **milik rekannya**, bukan modulnya sendiri
- [ ] Program dijalankan ulang setelah setiap live-edit
- [ ] Upload ke Google Drive / YouTube unlisted, set akses "siapa saja yang punya link"
- [ ] Link video dicantumkan di `README.md`
