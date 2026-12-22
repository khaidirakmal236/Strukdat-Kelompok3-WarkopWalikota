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
#  >>> SLOT MILIK KHAIDIR - tempel khaidir_format_rupiah() & KhaidirLaporanWarkop
# ============================================================================


# ============================================================================
#  PROGRAM UTAMA (CLI) - MENYATUKAN 4 MODUL
#  >>> SLOT MILIK KHAIDIR - tempel fungsi warkop_* dan pemanggilan warkop_main()
# ============================================================================
