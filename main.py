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

# ============================================================================
#  MODUL 2 - SUCI RAMADANI (246270009)
#  ANTREAN DAPUR BERBASIS PRIORITY QUEUE MANUAL (pointer head & tail)
#  >>> SLOT MILIK SUCI - tempel class SuciNodePesanan & SuciAntreanDapur di sini
# ============================================================================


# ============================================================================
#  MODUL 3 - AISYAH NAZHIFAH (246270023)
#  BAGIAN A: STACK UNDO (pointer top) | BAGIAN B: DLL RIWAYAT STRUK (prev & next)
#  >>> SLOT MILIK AISYAH - tempel 4 class Aisyah... di bawah ini
# ============================================================================


# ============================================================================
#  MODUL 4 - MOH. KHAIDIR AKMAL (246270012)
#  INSERTION SORT MANUAL + REKAP LAPORAN + FILE I/O
#  >>> SLOT MILIK KHAIDIR - tempel khaidir_format_rupiah() & KhaidirLaporanWarkop
# ============================================================================


# ============================================================================
#  PROGRAM UTAMA (CLI) - MENYATUKAN 4 MODUL
#  >>> SLOT MILIK KHAIDIR - tempel fungsi warkop_* dan pemanggilan warkop_main()
# ============================================================================
