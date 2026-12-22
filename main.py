# ============================================================================
#  PROYEK AKHIR MATA KULIAH STRUKTUR DATA (PYTHON OOP)
#  STUDI KASUS : SISTEM KASIR & ANTREAN DAPUR "WARKOP WALIKOTA"
#  KELOMPOK    : 3 (TIGA)
#  VARIAN WAJIB: Circular Singly Linked List | VIP Queue > Rp 50.000 |
#                Insertion Sort (Menu A-Z & Laporan Omzet Terbesar)
# ----------------------------------------------------------------------------
#  PEMBAGIAN MODUL ANGGOTA KELOMPOK (4 ORANG):
#  [MODUL 1] Nia Nurmila       (246270003) - Katalog Menu & Stok
#            Circular Singly Linked List  -> prefix: nia_  / class NiaXxx
#  [MODUL 2] Suci Ramadani     (246270009) - Antrean Dapur
#            Priority Queue VIP (head/tail) -> prefix: suci_ / class SuciXxx
#  [MODUL 3] Aisyah Nazhifah   (246270023) - Undo Item & Riwayat Struk
#            Stack manual + Doubly Linked List -> prefix: aisyah_ / class AisyahXxx
#  [MODUL 4] Moh. Khaidir Akmal(246270012) - Sorting Manual & Laporan
#            Insertion Sort + File I/O      -> prefix: khaidir_ / class KhaidirXxx
# ----------------------------------------------------------------------------
#  CATATAN KEPATUHAN BATASAN TEKNIS:
#  - TIDAK ADA satu pun baris import pada file ini.
#  - TIDAK memakai sorted() / list.sort() -> Insertion Sort ditulis manual.
#  - TIDAK memakai dict {}, set(), collections.deque, queue.Queue, list.pop(0).
#  - Seluruh perpindahan pointer (next, prev, top, head, tail) dirancang manual.
# ============================================================================


# ============================================================================
#  MODUL 1 - NIA NURMILA (246270003)
#  KATALOG MENU & STOK BERBASIS CIRCULAR SINGLY LINKED LIST
#  >>> SLOT MILIK NIA - tempel class NiaNodeMenu & NiaKatalogMenu di bawah ini
# ============================================================================

class NiaNodeMenu:
    """Node tunggal penyimpan satu data menu. Hanya punya pointer nia_next."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.nia_kode = kode
        self.nia_nama = nama
        self.nia_kategori = kategori
        self.nia_harga = harga
        self.nia_stok = stok
        self.nia_next = None      # pointer ke node berikutnya (melingkar)


class NiaKatalogMenu:
    """Circular Singly Linked List: node terakhir -> head."""

    def __init__(self):
        self.nia_head = None
        self.nia_jumlah = 0

    # -- menambah node baru di posisi paling belakang, lalu disambung ke head --
    def nia_tambah_menu(self, kode, nama, kategori, harga, stok):
        node_baru = NiaNodeMenu(kode, nama, kategori, harga, stok)

        if self.nia_head is None:
            self.nia_head = node_baru
            node_baru.nia_next = self.nia_head     # menunjuk dirinya sendiri
        else:
            node_akhir = self.nia_head
            while node_akhir.nia_next != self.nia_head:
                node_akhir = node_akhir.nia_next
            node_akhir.nia_next = node_baru
            node_baru.nia_next = self.nia_head     # menutup lingkaran

        self.nia_jumlah = self.nia_jumlah + 1
        return node_baru

    def nia_cari_menu(self, kode):
        if self.nia_head is None:
            return None

        node_jalan = self.nia_head
        while True:
            if node_jalan.nia_kode == kode:
                return node_jalan
            node_jalan = node_jalan.nia_next
            if node_jalan == self.nia_head:        # sudah kembali ke awal
                break
        return None

    # -- menghitung jumlah node aktif dengan menyusuri lingkaran --
    def nia_hitung_node(self):
        if self.nia_head is None:
            return 0
        total = 0
        node_jalan = self.nia_head
        while True:
            total = total + 1
            node_jalan = node_jalan.nia_next
            if node_jalan == self.nia_head:
                break
        return total

    # -- mengembalikan seluruh node sebagai array sementara (bahan sorting) --
    def nia_ambil_semua_node(self):
        kumpulan = []
        if self.nia_head is None:
            return kumpulan
        node_jalan = self.nia_head
        while True:
            kumpulan = kumpulan + [node_jalan]
            node_jalan = node_jalan.nia_next
            if node_jalan == self.nia_head:
                break
        return kumpulan

    # -- menampilkan katalog mengikuti urutan pointer saat ini --
    def nia_tampilkan_katalog(self, judul="KATALOG MENU WARKOP WALIKOTA"):
        print("")
        print("=" * 72)
        print(" " + judul)
        print("=" * 72)
        if self.nia_head is None:
            print(" (katalog masih kosong)")
            print("=" * 72)
            return

        print(" KODE | NAMA MENU                 | KATEGORI | HARGA      | STOK")
        print("-" * 72)
        node_jalan = self.nia_head
        while True:
            baris = " " + str(node_jalan.nia_kode).ljust(4)
            baris = baris + " | " + str(node_jalan.nia_nama).ljust(25)
            baris = baris + " | " + str(node_jalan.nia_kategori).ljust(8)
            baris = baris + " | " + khaidir_format_rupiah(node_jalan.nia_harga).ljust(10)
            baris = baris + " | " + str(node_jalan.nia_stok) + " porsi"
            print(baris)
            node_jalan = node_jalan.nia_next
            if node_jalan == self.nia_head:
                break
        print("-" * 72)
        print(" Total node aktif : " + str(self.nia_hitung_node()) + " menu")
        print(" Bukti circular   : node terakhir -> " + str(self.nia_head.nia_nama))
        print("=" * 72)

    # -- pengurangan stok real-time ketika pesanan masuk --
    def nia_kurangi_stok(self, kode, jumlah):
        node_menu = self.nia_cari_menu(kode)
        if node_menu is None:
            return False
        if node_menu.nia_stok < jumlah:
            return False
        node_menu.nia_stok = node_menu.nia_stok - jumlah
        return True

    # -- pengembalian stok ketika item dibatalkan lewat fitur Undo (Modul 3) --
    def nia_kembalikan_stok(self, kode, jumlah):
        node_menu = self.nia_cari_menu(kode)
        if node_menu is None:
            return False
        node_menu.nia_stok = node_menu.nia_stok + jumlah
        return True

# ============================================================================
#  MODUL 2 - SUCI RAMADANI (246270009)
#  ANTREAN DAPUR BERBASIS PRIORITY QUEUE MANUAL (pointer head & tail)
#  >>> SLOT MILIK SUCI - tempel class SuciNodePesanan & SuciAntreanDapur di sini
# ============================================================================
class SuciNodePesanan:
    """Node antrean dapur: membawa satu struk pesanan menuju dapur."""

    def __init__(self, nomor, pelanggan, daftar_item, total, status_vip):
        self.suci_nomor = nomor
        self.suci_pelanggan = pelanggan
        self.suci_daftar_item = daftar_item     # [[kode, nama, qty, subtotal], ...]
        self.suci_total = total
        self.suci_vip = status_vip
        self.suci_next = None                   # pointer ke antrean berikutnya


class SuciAntreanDapur:
    """Queue manual dua pointer: suci_head (dilayani) & suci_tail (paling akhir)."""

    AMBANG_VIP = 50000      # varian Kelompok 3: belanja > Rp 50.000 = VIP

    def __init__(self):
        self.suci_head = None
        self.suci_tail = None
        self.suci_panjang = 0



    def suci_enqueue(self, nomor, pelanggan, daftar_item, total):
            status_vip = total > SuciAntreanDapur.AMBANG_VIP
            node_baru = SuciNodePesanan(nomor, pelanggan, daftar_item, total, status_vip)
    
            if self.suci_head is None:
                self.suci_head = node_baru
                self.suci_tail = node_baru
            elif status_vip:
                node_baru.suci_next = self.suci_head     # potong barisan
                self.suci_head = node_baru
            else:
                self.suci_tail.suci_next = node_baru
                self.suci_tail = node_baru
    
            self.suci_panjang = self.suci_panjang + 1
    
            if status_vip:
                print(" >> JALUR VIP : belanja " + khaidir_format_rupiah(total) +
                      " > " + khaidir_format_rupiah(SuciAntreanDapur.AMBANG_VIP) +
                      ", pesanan " + pelanggan + " masuk antrean PALING DEPAN.")
            else:
                print(" >> JALUR REGULER : pesanan " + pelanggan +
                      " masuk di belakang (tail).")
            return node_baru


    def suci_dequeue(self):
            if self.suci_head is None:
                return None
            node_dilayani = self.suci_head
            self.suci_head = self.suci_head.suci_next
            if self.suci_head is None:
                self.suci_tail = None                    # antrean habis
            node_dilayani.suci_next = None
            self.suci_panjang = self.suci_panjang - 1
            return node_dilayani
    
        # -- PEEK: mengintip antrean terdepan tanpa mengeluarkannya --
    def suci_peek(self):
            return self.suci_head
    
    def suci_antrean_kosong(self):
            return self.suci_head is None
    
        # -- menampilkan isi antrean dari head sampai tail --
    def suci_tampilkan_antrean(self):
            print("")
            print("=" * 72)
            print(" ANTREAN DAPUR WARKOP WALIKOTA (FIFO + JALUR VIP)")
            print("=" * 72)
            if self.suci_head is None:
                print(" (dapur kosong, tidak ada pesanan menunggu)")
                print("=" * 72)
                return
    
            urutan = 0
            node_jalan = self.suci_head
            while node_jalan is not None:
                urutan = urutan + 1
                label = "VIP" if node_jalan.suci_vip else "REG"
                posisi = ""
                if node_jalan == self.suci_head:
                    posisi = "  <== HEAD (sedang dimasak)"
                if node_jalan == self.suci_tail:
                    posisi = posisi + "  <== TAIL"
                print(" " + str(urutan) + ". [" + label + "] Struk #" +
                      str(node_jalan.suci_nomor) + " - " + node_jalan.suci_pelanggan +
                      " - " + khaidir_format_rupiah(node_jalan.suci_total) + posisi)
                for item in node_jalan.suci_daftar_item:
                    print("        - " + str(item[1]) + " x" + str(item[2]))
                node_jalan = node_jalan.suci_next
            print("-" * 72)
            print(" Panjang antrean : " + str(self.suci_panjang) + " pesanan")
            print("=" * 72)
    

# ============================================================================
#  MODUL 3 - AISYAH NAZHIFAH (246270023)
#  BAGIAN A: STACK UNDO (pointer top) | BAGIAN B: DLL RIWAYAT STRUK (prev & next)
#  >>> SLOT MILIK AISYAH - tempel 4 class Aisyah... di bawah ini
# ============================================================================
class AisyahNodeStack:
    """Node stack: menyimpan satu item keranjang yang baru diinput kasir."""

    def __init__(self, item):
        self.aisyah_item = item          # [kode, nama, qty, subtotal]
        self.aisyah_next = None          # menunjuk node di bawahnya


class AisyahStackUndo:
    """Stack manual LIFO dengan satu pointer aisyah_top."""

    def __init__(self):
        self.aisyah_top = None
        self.aisyah_tinggi = 0

    # -- PUSH: node baru menjadi top, menunjuk top lama --
    def aisyah_push(self, item):
        node_baru = AisyahNodeStack(item)
        node_baru.aisyah_next = self.aisyah_top
        self.aisyah_top = node_baru
        self.aisyah_tinggi = self.aisyah_tinggi + 1

    # -- POP: mengangkat top lalu menurunkan pointer ke node di bawahnya --
    def aisyah_pop(self):
        if self.aisyah_top is None:
            return None
        node_angkat = self.aisyah_top
        self.aisyah_top = self.aisyah_top.aisyah_next
        node_angkat.aisyah_next = None
        self.aisyah_tinggi = self.aisyah_tinggi - 1
        return node_angkat.aisyah_item

    def aisyah_lihat_top(self):
        if self.aisyah_top is None:
            return None
        return self.aisyah_top.aisyah_item

    def aisyah_stack_kosong(self):
        return self.aisyah_top is None

    def aisyah_kosongkan(self):
        while self.aisyah_top is not None:
            self.aisyah_pop()

    def aisyah_tampilkan_stack(self):
        print("")
        print(" ISI STACK UNDO (dari TOP ke bawah):")
        if self.aisyah_top is None:
            print("  (stack kosong)")
            return
        node_jalan = self.aisyah_top
        nomor = 0
        while node_jalan is not None:
            nomor = nomor + 1
            tanda = "  <== TOP" if node_jalan == self.aisyah_top else ""
            print("  " + str(nomor) + ". " + str(node_jalan.aisyah_item[1]) +
                  " x" + str(node_jalan.aisyah_item[2]) + tanda)
            node_jalan = node_jalan.aisyah_next

class AisyahNodeStruk:
    """Node struk lunas: punya dua pointer (aisyah_prev & aisyah_next)."""

    def __init__(self, nomor, pelanggan, daftar_item, total):
        self.aisyah_nomor = nomor
        self.aisyah_pelanggan = pelanggan
        self.aisyah_daftar_item = daftar_item
        self.aisyah_total = total
        self.aisyah_prev = None
        self.aisyah_next = None

class AisyahRiwayatStruk:
    """Doubly Linked List riwayat struk + kursor navigasi maju/mundur."""

    def __init__(self):
        self.aisyah_head = None
        self.aisyah_tail = None
        self.aisyah_kursor = None
        self.aisyah_jumlah = 0

    # -- menyambung struk lunas di ujung belakang (dua arah) --
    def aisyah_tambah_struk(self, nomor, pelanggan, daftar_item, total):
        node_baru = AisyahNodeStruk(nomor, pelanggan, daftar_item, total)
        if self.aisyah_head is None:
            self.aisyah_head = node_baru
            self.aisyah_tail = node_baru
        else:
            node_baru.aisyah_prev = self.aisyah_tail
            self.aisyah_tail.aisyah_next = node_baru
            self.aisyah_tail = node_baru
        self.aisyah_kursor = node_baru
        self.aisyah_jumlah = self.aisyah_jumlah + 1
        return node_baru

    def aisyah_mundur(self):
        if self.aisyah_kursor is None:
            return None
        if self.aisyah_kursor.aisyah_prev is None:
            print(" (sudah di struk paling awal, pointer prev = None)")
            return self.aisyah_kursor
        self.aisyah_kursor = self.aisyah_kursor.aisyah_prev
        return self.aisyah_kursor

    # -- navigasi maju mengikuti pointer next --
    def aisyah_maju(self):
        if self.aisyah_kursor is None:
            return None
        if self.aisyah_kursor.aisyah_next is None:
            print(" (sudah di struk paling akhir, pointer next = None)")
            return self.aisyah_kursor
        self.aisyah_kursor = self.aisyah_kursor.aisyah_next
        return self.aisyah_kursor

    def aisyah_cetak_struk(self, node_struk):
        print("")
        print("+" + "-" * 44 + "+")
        print("|        WARKOP WALIKOTA - STRUK LUNAS       |")
        print("+" + "-" * 44 + "+")
        if node_struk is None:
            print("| (belum ada struk tersimpan)                |")
            print("+" + "-" * 44 + "+")
            return
        print(" No. Struk  : #" + str(node_struk.aisyah_nomor))
        print(" Pelanggan  : " + str(node_struk.aisyah_pelanggan))
        print(" " + "-" * 44)
        for item in node_struk.aisyah_daftar_item:
            print(" " + str(item[1]).ljust(24) + " x" + str(item[2]).ljust(3) +
                  " " + khaidir_format_rupiah(item[3]))
        print(" " + "-" * 44)
        print(" TOTAL      : " + khaidir_format_rupiah(node_struk.aisyah_total))
        penanda_prev = "None" if node_struk.aisyah_prev is None else ("#" + str(node_struk.aisyah_prev.aisyah_nomor))
        penanda_next = "None" if node_struk.aisyah_next is None else ("#" + str(node_struk.aisyah_next.aisyah_nomor))
        print(" prev -> " + penanda_prev + "   |   next -> " + penanda_next)
        print("+" + "-" * 44 + "+")

    def aisyah_tampilkan_semua(self):
        print("")
        print(" RANTAI RIWAYAT STRUK (head -> tail):")
        if self.aisyah_head is None:
            print("  (belum ada struk)")
            return
        teks = "  None <-> "
        node_jalan = self.aisyah_head
        while node_jalan is not None:
            teks = teks + "#" + str(node_jalan.aisyah_nomor) + " <-> "
            node_jalan = node_jalan.aisyah_next
        print(teks + "None")
    


# ============================================================================
#  MODUL 4 - MOH. KHAIDIR AKMAL (246270012)
#  INSERTION SORT MANUAL + REKAP LAPORAN + FILE I/O
#  VARIAN KELOMPOK 3: Menu diurutkan Nama Alfabetis A-Z,
#                     Laporan transaksi diurutkan dari Omzet Terbesar.
#  Dilarang keras memakai sorted() / .sort() -> semua geseran ditulis manual.
# ============================================================================

def khaidir_format_rupiah(angka):
    """Mengubah 15000 menjadi 'Rp 15.000' tanpa library apa pun."""
    teks = str(int(angka))
    hasil = ""
    hitung = 0
    posisi = len(teks) - 1
    while posisi >= 0:
        hasil = teks[posisi] + hasil
        hitung = hitung + 1
        if hitung % 3 == 0 and posisi > 0:
            hasil = "." + hasil
        posisi = posisi - 1
    return "Rp " + hasil


class KhaidirLaporanWarkop:
    """Insertion Sort manual + penulisan laporan_warkop_walikota.txt."""

    NAMA_FILE = "laporan_warkop_walikota.txt"

    def __init__(self):
        self.khaidir_transaksi = []     # [[nomor, pelanggan, total], ...]
        self.khaidir_rekap_menu = []    # [[kode, nama, qty, omzet], ...]

    # -- mencatat satu struk lunas ke dalam bahan laporan --
    def khaidir_catat_transaksi(self, nomor, pelanggan, daftar_item, total):
        self.khaidir_transaksi = self.khaidir_transaksi + [[nomor, pelanggan, total]]
        for item in daftar_item:
            ditemukan = False
            indeks = 0
            while indeks < len(self.khaidir_rekap_menu):
                if self.khaidir_rekap_menu[indeks][0] == item[0]:
                    self.khaidir_rekap_menu[indeks][2] = self.khaidir_rekap_menu[indeks][2] + item[2]
                    self.khaidir_rekap_menu[indeks][3] = self.khaidir_rekap_menu[indeks][3] + item[3]
                    ditemukan = True
                indeks = indeks + 1
            if ditemukan == False:
                self.khaidir_rekap_menu = self.khaidir_rekap_menu + [[item[0], item[1], item[2], item[3]]]

    # ---------------- INSERTION SORT 1: MENU NAMA A-Z (ASCENDING) -----------
    def khaidir_insertion_sort_menu_az(self, array_node):
        """Menggeser elemen besar ke kanan lalu menyisipkan kunci di celahnya."""
        data = []
        for node in array_node:
            data = data + [node]

        i = 1
        while i < len(data):
            kunci = data[i]
            j = i - 1
            # perbandingan string huruf demi huruf, bukan fungsi instan
            while j >= 0 and self.khaidir_bandingkan_teks(data[j].nia_nama, kunci.nia_nama) > 0:
                data[j + 1] = data[j]          # geser kanan
                j = j - 1
            data[j + 1] = kunci                # sisipkan di celah
            i = i + 1
        return data

    # -- pembanding teks manual (case-insensitive) : -1 / 0 / 1 --
    def khaidir_bandingkan_teks(self, teks_a, teks_b):
        a = self.khaidir_ke_huruf_kecil(teks_a)
        b = self.khaidir_ke_huruf_kecil(teks_b)
        batas = len(a)
        if len(b) < batas:
            batas = len(b)
        i = 0
        while i < batas:
            if ord(a[i]) < ord(b[i]):
                return -1
            if ord(a[i]) > ord(b[i]):
                return 1
            i = i + 1
        if len(a) < len(b):
            return -1
        if len(a) > len(b):
            return 1
        return 0

    def khaidir_ke_huruf_kecil(self, teks):
        hasil = ""
        for huruf in teks:
            kode = ord(huruf)
            if kode >= 65 and kode <= 90:
                hasil = hasil + chr(kode + 32)
            else:
                hasil = hasil + huruf
        return hasil

    # -------- INSERTION SORT 2: TRANSAKSI OMZET TERBESAR (DESCENDING) -------
    def khaidir_insertion_sort_omzet(self, array_data, indeks_nilai):
        data = []
        for baris in array_data:
            data = data + [baris]

        i = 1
        while i < len(data):
            kunci = data[i]
            j = i - 1
            # tanda '<' membuat urutan menjadi DESCENDING (terbesar di depan)
            while j >= 0 and data[j][indeks_nilai] < kunci[indeks_nilai]:
                data[j + 1] = data[j]
                j = j - 1
            data[j + 1] = kunci
            i = i + 1
        return data

    def khaidir_hitung_total_omzet(self):
        total = 0
        for baris in self.khaidir_transaksi:
            total = total + baris[2]
        return total

    # ---------------- TUTUP KASIR: REKAP LAYAR + SIMPAN FILE ----------------
    def khaidir_tutup_kasir(self, katalog):
        menu_terurut = self.khaidir_insertion_sort_menu_az(katalog.nia_ambil_semua_node())
        transaksi_terurut = self.khaidir_insertion_sort_omzet(self.khaidir_transaksi, 2)
        rekap_terurut = self.khaidir_insertion_sort_omzet(self.khaidir_rekap_menu, 3)
        total_omzet = self.khaidir_hitung_total_omzet()

        baris_laporan = []
        baris_laporan = baris_laporan + ["=" * 64]
        baris_laporan = baris_laporan + ["      LAPORAN PENUTUPAN KASIR - WARKOP WALIKOTA"]
        baris_laporan = baris_laporan + ["      Kelompok 3 - Mata Kuliah Struktur Data"]
        baris_laporan = baris_laporan + ["      Algoritma Sorting : INSERTION SORT (manual)"]
        baris_laporan = baris_laporan + ["=" * 64]
        baris_laporan = baris_laporan + [""]
        baris_laporan = baris_laporan + ["A. DAFTAR MENU URUT NAMA ALFABETIS (A-Z)"]
        baris_laporan = baris_laporan + ["-" * 64]
        nomor = 0
        for node in menu_terurut:
            nomor = nomor + 1
            baris_laporan = baris_laporan + [
                " " + str(nomor) + ". [" + str(node.nia_kode) + "] " +
                str(node.nia_nama).ljust(26) + " " +
                khaidir_format_rupiah(node.nia_harga).ljust(11) +
                " sisa stok: " + str(node.nia_stok)]
        baris_laporan = baris_laporan + [""]
        baris_laporan = baris_laporan + ["B. TRANSAKSI URUT OMZET TERBESAR"]
        baris_laporan = baris_laporan + ["-" * 64]
        if len(transaksi_terurut) == 0:
            baris_laporan = baris_laporan + [" (belum ada transaksi hari ini)"]
        else:
            nomor = 0
            for baris in transaksi_terurut:
                nomor = nomor + 1
                baris_laporan = baris_laporan + [
                    " " + str(nomor) + ". Struk #" + str(baris[0]) + " - " +
                    str(baris[1]).ljust(18) + " " + khaidir_format_rupiah(baris[2])]
        baris_laporan = baris_laporan + [""]
        baris_laporan = baris_laporan + ["C. REKAP MENU TERLARIS URUT OMZET TERBESAR"]
        baris_laporan = baris_laporan + ["-" * 64]
        if len(rekap_terurut) == 0:
            baris_laporan = baris_laporan + [" (belum ada menu terjual)"]
        else:
            nomor = 0
            for baris in rekap_terurut:
                nomor = nomor + 1
                baris_laporan = baris_laporan + [
                    " " + str(nomor) + ". " + str(baris[1]).ljust(26) +
                    " terjual " + str(baris[2]).rjust(3) + " porsi   omzet " +
                    khaidir_format_rupiah(baris[3])]
        baris_laporan = baris_laporan + [""]
        baris_laporan = baris_laporan + ["-" * 64]
        baris_laporan = baris_laporan + [" JUMLAH TRANSAKSI : " + str(len(self.khaidir_transaksi)) + " struk"]
        baris_laporan = baris_laporan + [" TOTAL OMZET      : " + khaidir_format_rupiah(total_omzet)]
        baris_laporan = baris_laporan + ["=" * 64]

        for baris in baris_laporan:
            print(baris)

        berkas = open(KhaidirLaporanWarkop.NAMA_FILE, "w")
        for baris in baris_laporan:
            berkas.write(baris + "\n")
        berkas.close()
        print("")
        print(" >> Laporan berhasil disimpan ke file: " + KhaidirLaporanWarkop.NAMA_FILE)


# ============================================================================
#  PROGRAM UTAMA (CLI) - MENYATUKAN 4 MODUL
# ============================================================================

def warkop_data_master(katalog):
    """Inisialisasi data master menu awal ke dalam Circular Linked List."""
    katalog.nia_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10)
    katalog.nia_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8)
    katalog.nia_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5)
    katalog.nia_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12)


def warkop_transaksi_baru(katalog, antrean, stack_undo, riwayat, laporan, nomor_struk):
    """Alur kasir: input item -> Undo (Stack) -> bayar -> Queue + DLL + Laporan."""
    print("")
    print("=" * 72)
    print(" TRANSAKSI BARU - STRUK #" + str(nomor_struk))
    print("=" * 72)
    nama_pelanggan = input(" Nama pelanggan : ").strip()
    if nama_pelanggan == "":
        nama_pelanggan = "Pelanggan " + str(nomor_struk)

    keranjang = []
    stack_undo.aisyah_kosongkan()

    while True:
        total_sementara = 0
        for item in keranjang:
            total_sementara = total_sementara + item[3]

        print("")
        print(" Keranjang saat ini (" + str(len(keranjang)) + " item) = " +
              khaidir_format_rupiah(total_sementara))
        for item in keranjang:
            print("   - " + str(item[1]) + " x" + str(item[2]) +
                  "  " + khaidir_format_rupiah(item[3]))
        print(" Ketik KODE MENU | 'U' untuk Undo item terakhir | 'S' untuk Selesai & Bayar | 'B' Batal")
        pilihan = input(" >> ").strip().upper()

        if pilihan == "B":
            # kembalikan seluruh stok yang sudah terpotong
            for item in keranjang:
                katalog.nia_kembalikan_stok(item[0], item[2])
            stack_undo.aisyah_kosongkan()
            print(" Transaksi dibatalkan, seluruh stok dikembalikan.")
            return False

        if pilihan == "U":
            item_batal = stack_undo.aisyah_pop()
            if item_batal is None:
                print(" Stack kosong, tidak ada item yang bisa di-Undo.")
            else:
                katalog.nia_kembalikan_stok(item_batal[0], item_batal[2])
                del keranjang[len(keranjang) - 1]
                print(" UNDO: '" + str(item_batal[1]) + " x" + str(item_batal[2]) +
                      "' dikeluarkan dari keranjang (pop dari TOP stack).")
                print(" Stok " + str(item_batal[1]) + " dikembalikan +" + str(item_batal[2]))
            continue

        if pilihan == "S":
            if len(keranjang) == 0:
                print(" Keranjang masih kosong.")
                continue
            break

        if pilihan.isdigit() == False:
            print(" Input tidak dikenali.")
            continue

        node_menu = katalog.nia_cari_menu(int(pilihan))
        if node_menu is None:
            print(" Kode menu tidak ditemukan di katalog.")
            continue

        print(" Menu dipilih : " + node_menu.nia_nama +
              " (" + khaidir_format_rupiah(node_menu.nia_harga) +
              ", stok " + str(node_menu.nia_stok) + ")")
        teks_qty = input(" Jumlah porsi : ").strip()
        if teks_qty.isdigit() == False or int(teks_qty) <= 0:
            print(" Jumlah tidak valid.")
            continue
        qty = int(teks_qty)

        if katalog.nia_kurangi_stok(node_menu.nia_kode, qty) == False:
            print(" Stok tidak mencukupi. Sisa stok hanya " + str(node_menu.nia_stok))
            continue

        item_baru = [node_menu.nia_kode, node_menu.nia_nama, qty, node_menu.nia_harga * qty]
        keranjang = keranjang + [item_baru]
        stack_undo.aisyah_push(item_baru)
        print(" Item ditambahkan & di-PUSH ke stack. Stok real-time sekarang: " +
              str(node_menu.nia_stok))

    total_bayar = 0
    for item in keranjang:
        total_bayar = total_bayar + item[3]

    print("")
    print(" TOTAL BAYAR : " + khaidir_format_rupiah(total_bayar))
    antrean.suci_enqueue(nomor_struk, nama_pelanggan, keranjang, total_bayar)
    node_struk = riwayat.aisyah_tambah_struk(nomor_struk, nama_pelanggan, keranjang, total_bayar)
    laporan.khaidir_catat_transaksi(nomor_struk, nama_pelanggan, keranjang, total_bayar)
    stack_undo.aisyah_kosongkan()
    riwayat.aisyah_cetak_struk(node_struk)
    return True


def warkop_menu_riwayat(riwayat):
    if riwayat.aisyah_head is None:
        print(" Belum ada struk lunas yang tersimpan.")
        return
    riwayat.aisyah_tampilkan_semua()
    riwayat.aisyah_cetak_struk(riwayat.aisyah_kursor)
    while True:
        print(" [P] Prev (mundur) | [N] Next (maju) | [K] Kembali")
        arah = input(" >> ").strip().upper()
        if arah == "P":
            riwayat.aisyah_cetak_struk(riwayat.aisyah_mundur())
        elif arah == "N":
            riwayat.aisyah_cetak_struk(riwayat.aisyah_maju())
        elif arah == "K":
            return
        else:
            print(" Pilihan tidak dikenali.")


def warkop_main():
    katalog = NiaKatalogMenu()
    antrean = SuciAntreanDapur()
    stack_undo = AisyahStackUndo()
    riwayat = AisyahRiwayatStruk()
    laporan = KhaidirLaporanWarkop()

    warkop_data_master(katalog)
    nomor_struk = 1

    print("")
    print("#" * 72)
    print("#  SISTEM KASIR & ANTREAN DAPUR - WARKOP WALIKOTA                      #")
    print("#  Kelompok 3 | Struktur Data | Circular SLL - VIP Queue - Insertion   #")
    print("#" * 72)

    while True:
        print("")
        print("-" * 72)
        print(" MENU UTAMA")
        print(" 1. Tampilkan Katalog Menu          (Modul 1 - Nia)")
        print(" 2. Transaksi Baru / Kasir          (Modul 1+3A - Nia & Aisyah)")
        print(" 3. Lihat Antrean Dapur             (Modul 2 - Suci)")
        print(" 4. Proses Pesanan Dapur (Dequeue)  (Modul 2 - Suci)")
        print(" 5. Riwayat Struk Maju/Mundur       (Modul 3B - Aisyah)")
        print(" 6. Urutkan Menu Nama A-Z           (Modul 4 - Khaidir)")
        print(" 7. TUTUP KASIR & Simpan Laporan    (Modul 4 - Khaidir)")
        print(" 0. Keluar Program")
        print("-" * 72)
        pilihan = input(" Pilih menu : ").strip()

        if pilihan == "1":
            katalog.nia_tampilkan_katalog()

        elif pilihan == "2":
            berhasil = warkop_transaksi_baru(katalog, antrean, stack_undo,
                                             riwayat, laporan, nomor_struk)
            if berhasil:
                nomor_struk = nomor_struk + 1

        elif pilihan == "3":
            antrean.suci_tampilkan_antrean()

        elif pilihan == "4":
            if antrean.suci_antrean_kosong():
                print(" Antrean dapur kosong.")
            else:
                intip = antrean.suci_peek()
                print(" PEEK: pesanan terdepan -> Struk #" + str(intip.suci_nomor) +
                      " (" + intip.suci_pelanggan + ")")
                selesai = antrean.suci_dequeue()
                print(" DEQUEUE: pesanan Struk #" + str(selesai.suci_nomor) + " milik " +
                      selesai.suci_pelanggan + " SELESAI dimasak.")
                print(" Pointer head bergeser ke antrean berikutnya.")
                antrean.suci_tampilkan_antrean()

        elif pilihan == "5":
            warkop_menu_riwayat(riwayat)

        elif pilihan == "6":
            terurut = laporan.khaidir_insertion_sort_menu_az(katalog.nia_ambil_semua_node())
            print("")
            print("=" * 72)
            print(" HASIL INSERTION SORT - MENU URUT NAMA ALFABETIS (A-Z)")
            print("=" * 72)
            nomor = 0
            for node in terurut:
                nomor = nomor + 1
                print(" " + str(nomor) + ". [" + str(node.nia_kode) + "] " +
                      str(node.nia_nama).ljust(26) + " " +
                      khaidir_format_rupiah(node.nia_harga).ljust(11) +
                      " stok " + str(node.nia_stok))
            print("=" * 72)
            print(" Catatan: urutan node asli di Linked List TIDAK diubah,")
            print(" sorting bekerja pada array sementara hasil traversal.")

        elif pilihan == "7":
            laporan.khaidir_tutup_kasir(katalog)
            print("")
            print(" Kasir ditutup. Terima kasih.")
            break

        elif pilihan == "0":
            print(" Program selesai. Sampai jumpa.")
            break

        else:
            print(" Pilihan tidak tersedia.")


warkop_main()
