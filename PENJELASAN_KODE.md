# PENJELASAN KODE PER MODUL — BEKAL JAWAB DOSEN & BEDAH POINTER

Baca **hanya bagian modulmu** dulu sampai paham, baru baca sekilas modul teman
(karena nanti ada live-edit silang). Setiap bagian ditutup dengan daftar
**pertanyaan jebakan dosen** beserta jawabannya.

---

# MODUL 1 — NIA NURMILA
## Circular Singly Linked List untuk Katalog Menu

### Inti konsepnya
Linked List biasa berakhir di `None`. Circular Linked List **tidak pernah bertemu
`None`** — pointer `next` dari node terakhir dibelokkan kembali ke `head`,
sehingga rantainya melingkar seperti cincin.

```
head
 |
 v
[104] -> [102] -> [107] -> [101]
 ^                            |
 |____________________________|
        (next node terakhir kembali ke head)
```

### Pergeseran pointer saat `nia_tambah_menu()`

**Kasus 1 — list masih kosong:**
```python
self.nia_head = node_baru
node_baru.nia_next = self.nia_head   # node menunjuk DIRINYA SENDIRI
```
Satu node sendirian pun tetap melingkar: `next`-nya menunjuk dirinya sendiri.

**Kasus 2 — list sudah berisi:**
```python
node_akhir = self.nia_head
while node_akhir.nia_next != self.nia_head:   # jalan sampai ketemu node terakhir
    node_akhir = node_akhir.nia_next
node_akhir.nia_next = node_baru               # sambung node lama -> node baru
node_baru.nia_next = self.nia_head            # tutup lingkaran lagi
```
Perhatikan syarat `while`-nya: **bukan** `!= None`, tapi `!= self.nia_head`.
Inilah pembeda utama Circular SLL dari Singly Linked List biasa.

### Pola traversal melingkar (dipakai di hampir semua method)
```python
node_jalan = self.nia_head
while True:
    # ...proses node...
    node_jalan = node_jalan.nia_next
    if node_jalan == self.nia_head:   # sudah satu putaran penuh -> berhenti
        break
```
Kalau pengecekan `if node_jalan == self.nia_head` ini dihapus, program akan
**infinite loop** selamanya. Ini bukti nyata bahwa list-nya benar-benar melingkar.

### Pengurangan stok real-time
`nia_kurangi_stok()` tidak membuat salinan data. Ia memanggil `nia_cari_menu()`
untuk mendapatkan **referensi node aslinya**, lalu mengubah `node_menu.nia_stok`
langsung di dalam node. Jadi begitu kasir menambah item, angka stok di katalog
ikut berubah saat itu juga.

### Pertanyaan jebakan dosen
**T: Kenapa tidak pakai `while node != None`?**
J: Karena pada Circular Linked List tidak ada node yang `next`-nya `None`. Node
terakhir menunjuk kembali ke head, jadi kondisi berhenti harus dibandingkan
dengan `head`, bukan dengan `None`.

**T: Apa kelebihan Circular dibanding Singly biasa untuk kasus warkop?**
J: Katalog bisa ditelusuri terus-menerus tanpa perlu reset ke head — cocok untuk
tampilan menu berputar (digital signage) atau rotasi rekomendasi menu.

**T: Bagaimana kamu mencegah infinite loop?**
J: Setiap traversal selalu menyimpan posisi `head` di awal dan berhenti tepat
ketika pointer jalan kembali menyentuh `head`.

**T: Kenapa `nia_ambil_semua_node()` mengembalikan list biasa?**
J: List itu hanya **array sementara berisi referensi node** sebagai bahan sorting,
bukan pengganti struktur data. Struktur aslinya tetap Circular Linked List dan
urutan node aslinya tidak diubah oleh sorting.

---

# MODUL 2 — SUCI RAMADANI
## Priority Queue Dapur dengan Jalur VIP (> Rp 50.000)

### Inti konsepnya
Queue normal bersifat FIFO: masuk lewat `tail`, keluar lewat `head`. Varian
Kelompok 3 menambahkan **prioritas**: pelanggan dengan belanja di atas
Rp 50.000 boleh memotong barisan dan langsung disisipkan di depan `head`.

```
REGULER (masuk dari belakang):
head                              tail
 v                                 v
[Ani] -> [Rudi] -> [Sari] -> [BARU]

VIP (menyisip di depan):
        head                       tail
         v                          v
[VIP BARU] -> [Ani] -> [Rudi] -> [Sari]
```

### Pergeseran pointer saat `suci_enqueue()`

**Kasus 1 — antrean kosong:** `head` dan `tail` sama-sama menunjuk node baru.
```python
self.suci_head = node_baru
self.suci_tail = node_baru
```

**Kasus 2 — VIP (total > 50000):** node baru menunjuk head lama, lalu head pindah.
```python
node_baru.suci_next = self.suci_head   # node baru menggandeng barisan lama
self.suci_head = node_baru             # head bergeser ke node baru
```
Perhatikan: `tail` **tidak disentuh sama sekali**, karena ujung belakang tidak berubah.

**Kasus 3 — Reguler:** disambung di belakang, `tail` bergeser.
```python
self.suci_tail.suci_next = node_baru   # node lama terakhir menunjuk node baru
self.suci_tail = node_baru             # tail pindah ke node baru
```

### Pergeseran pointer saat `suci_dequeue()`
```python
node_dilayani = self.suci_head         # simpan dulu yang mau dilayani
self.suci_head = self.suci_head.suci_next   # head maju satu langkah
if self.suci_head is None:
    self.suci_tail = None              # antrean habis, tail ikut dikosongkan
node_dilayani.suci_next = None         # putus hubungan, cegah kebocoran pointer
```
Baris `if self.suci_head is None: self.suci_tail = None` sering dilupakan
mahasiswa. Tanpa baris itu, `tail` masih menunjuk node yang sudah keluar dan
`enqueue` berikutnya akan menyambung ke node hantu.

### Pertanyaan jebakan dosen
**T: Kenapa `peek` beda dengan `dequeue`?**
J: `peek` hanya **membaca** node di `head` tanpa menggeser pointer, sedangkan
`dequeue` mengeluarkan node itu dan memajukan `head`.

**T: Kalau ada 2 pelanggan VIP berturut-turut, siapa yang didahulukan?**
J: VIP yang datang **belakangan**, karena setiap VIP disisipkan di depan `head`.
Antar sesama VIP sifatnya jadi LIFO. Kalau diinginkan FIFO antar VIP, enqueue-nya
harus menelusuri sampai VIP terakhir dulu baru menyisip di belakangnya.

**T: Kenapa tidak pakai `collections.deque` atau `list.pop(0)`?**
J: Dilarang oleh ketentuan tugas, dan tujuannya memang agar kami merancang
sendiri manipulasi pointer `head` dan `tail`. `pop(0)` juga berbiaya O(n) karena
menggeser seluruh elemen, sedangkan `dequeue` berbasis pointer hanya O(1).

**T: Berapa kompleksitas enqueue VIP-mu?**
J: O(1), karena penyisipan di depan `head` tidak memerlukan traversal sama sekali.

---

# MODUL 3 — AISYAH NAZHIFAH
## Bagian A: Stack Undo · Bagian B: Doubly Linked List Riwayat Struk

### A. Stack manual (LIFO) — pointer `top`
Kasir sering salah input. Setiap item yang ditambahkan ke keranjang juga
di-`push` ke stack. Ketika kasir menekan `U`, item paling atas di-`pop` dan
stoknya dikembalikan ke katalog.

```
PUSH item baru:                    POP:
  top                                top
   v                                  v
[Pisang] -> [Kopi] -> None    =>  [Kopi] -> None
 (baru)                            (Pisang terangkat keluar)
```

```python
# PUSH - node baru jadi top, menggandeng top lama
node_baru.aisyah_next = self.aisyah_top
self.aisyah_top = node_baru

# POP - angkat top, turunkan pointer ke node di bawahnya
node_angkat = self.aisyah_top
self.aisyah_top = self.aisyah_top.aisyah_next
node_angkat.aisyah_next = None      # putus hubungan
```
Urutan dua baris pada PUSH **tidak boleh dibalik**. Kalau `self.aisyah_top`
diubah lebih dulu, node lama kehilangan alamat dan seluruh isi stack hilang.

### B. Doubly Linked List riwayat struk — pointer `prev` & `next`
Setiap struk lunas disimpan sebagai node dengan dua pointer, sehingga kasir bisa
menelusuri riwayat maju dan mundur.

```
None <- [#1] <-> [#2] <-> [#3] -> None
         ^                  ^
        head               tail
                            ^
                         kursor
```

```python
# TAMBAH STRUK di belakang (tail)
node_baru.aisyah_prev = self.aisyah_tail   # struk baru melihat ke belakang
self.aisyah_tail.aisyah_next = node_baru   # struk lama melihat ke depan
self.aisyah_tail = node_baru               # tail bergeser

# NAVIGASI
self.aisyah_kursor = self.aisyah_kursor.aisyah_prev   # mundur
self.aisyah_kursor = self.aisyah_kursor.aisyah_next   # maju
```
Dua baris penyambungan `prev` dan `next` harus **sepasang**. Kalau hanya salah
satu yang diisi, navigasi mundur akan putus di tengah jalan.

### Pertanyaan jebakan dosen
**T: Kenapa Undo pakai Stack, bukan Queue?**
J: Karena pembatalan selalu mengenai item **yang paling terakhir** diinput. Itu
sifat LIFO (Last In First Out), yang persis merupakan karakter Stack.

**T: Apa yang terjadi pada stok ketika Undo?**
J: Item yang di-`pop` membawa data kode menu dan jumlahnya, lalu dipakai memanggil
`nia_kembalikan_stok()` milik Modul 1, sehingga stok di node katalog bertambah lagi.

**T: Kenapa stack dikosongkan setelah pembayaran?**
J: Karena transaksi sudah lunas dan tidak boleh di-Undo lagi. Stack hanya hidup
selama satu sesi input keranjang.

**T: Kenapa riwayat struk pakai DLL, bukan Singly?**
J: Karena dibutuhkan navigasi **dua arah**. Dengan Singly, untuk mundur satu
struk kita harus mengulang traversal dari `head` setiap kali — O(n). Dengan
pointer `prev`, mundur cukup O(1).

**T: Berapa pointer yang berubah saat menambah node di tengah DLL?**
J: Empat: `prev` dan `next` milik node baru, `next` milik node sebelumnya, dan
`prev` milik node sesudahnya.

---

# MODUL 4 — MOH. KHAIDIR AKMAL
## Insertion Sort Manual + Rekap Laporan + File I/O

### Inti konsepnya
Insertion Sort bekerja seperti menyusun kartu di tangan: ambil satu kartu
(`kunci`), geser semua kartu yang lebih besar ke kanan, lalu sisipkan kartu itu
di celah yang terbuka.

```
Awal : [Kopi] [Es Teh] [Pisang] [Jalangkote]
i=1  : kunci = Es Teh   -> Kopi digeser kanan -> [Es Teh][Kopi][Pisang][Jalangkote]
i=2  : kunci = Pisang   -> tidak ada yang digeser -> tetap
i=3  : kunci = Jalangkote -> Pisang & Kopi digeser -> [Es Teh][Jalangkote][Kopi][Pisang]
```

### Mekanisme geser & sisip
```python
i = 1
while i < len(data):
    kunci = data[i]                 # kartu yang mau disisipkan
    j = i - 1
    while j >= 0 and self.khaidir_bandingkan_teks(data[j].nia_nama, kunci.nia_nama) > 0:
        data[j + 1] = data[j]       # GESER elemen besar ke kanan
        j = j - 1
    data[j + 1] = kunci             # SISIPKAN kunci di celah
    i = i + 1
```
Dua hal yang wajib bisa dijelaskan:
1. `data[j + 1] = data[j]` adalah **penggeseran**, bukan penukaran (swap).
   Elemen `kunci` sudah disimpan di variabel terpisah, jadi tidak tertimpa.
2. Tanda pembanding menentukan arah: `> 0` = **Ascending (A–Z)**,
   kalau diubah jadi `< 0` langsung berubah jadi **Descending (Z–A)**.

### Pembanding teks manual
Karena dilarang mengandalkan fungsi instan, perbandingan nama dilakukan
huruf demi huruf memakai `ord()`:
```python
if ord(a[i]) < ord(b[i]): return -1
if ord(a[i]) > ord(b[i]): return 1
```
Huruf diseragamkan dulu jadi huruf kecil lewat `khaidir_ke_huruf_kecil()`
(menambah 32 pada kode ASCII A–Z), supaya "es teh" dan "Es Teh" diperlakukan sama.

### Sorting omzet terbesar (Descending)
Memakai algoritma yang sama persis, hanya pembandingnya berubah arah:
```python
while j >= 0 and data[j][indeks_nilai] < kunci[indeks_nilai]:
```
Tanda `<` membuat elemen **yang lebih kecil** digeser ke kanan, sehingga nilai
terbesar terdorong ke depan. Parameter `indeks_nilai` membuat satu fungsi ini
bisa dipakai dua kali: untuk total transaksi (indeks 2) dan omzet menu (indeks 3).

### File I/O tanpa import
```python
berkas = open(KhaidirLaporanWarkop.NAMA_FILE, "w")
for baris in baris_laporan:
    berkas.write(baris + "\n")
berkas.close()
```
`open()` adalah fungsi built-in Python, bukan library, jadi tidak melanggar
larangan `import`. Mode `"w"` menimpa laporan lama setiap kali kasir ditutup.

### Pertanyaan jebakan dosen
**T: Kenapa Insertion Sort, bukan Bubble Sort?**
J: Karena varian Kelompok 3 mewajibkannya. Secara karakter, Insertion Sort juga
lebih efisien untuk data yang hampir terurut — kompleksitas terbaiknya O(n)
sedangkan Bubble Sort tetap O(n²) tanpa flag optimasi.

**T: Berapa kompleksitas waktunya?**
J: Terbaik O(n) saat data sudah terurut (loop dalam langsung berhenti), terburuk
dan rata-rata O(n²) saat data terbalik. Ruangnya O(1) karena penyisipan
dilakukan di tempat.

**T: Apakah sorting mengubah urutan node di Linked List?**
J: Tidak. Sorting bekerja pada array sementara berisi **referensi** node hasil
traversal. Rantai `next` pada Circular Linked List tetap utuh, sehingga opsi 1
dan opsi 6 menampilkan urutan yang berbeda.

**T: Insertion Sort itu stabil atau tidak?**
J: Stabil — karena penggeseran hanya dilakukan ketika elemen kiri **benar-benar
lebih besar** (`> 0`), bukan ketika sama besar. Dua data bernilai sama tidak
saling mendahului.
