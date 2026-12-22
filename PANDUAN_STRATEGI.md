# STRATEGI EKSEKUSI CEPAT — KELOMPOK 3 (4 ORANG, MODE NGUMPUL DI CAFE)

Target: repositori GitHub rapi + program jalan + video 5–7 menit selesai dalam
**± 3 jam** dari sekarang. Kuncinya satu: **jangan ada yang menganggur menunggu
laptop orang lain.**

---

## PRINSIP UTAMA

1. **Ketik paralel, commit estafet.** Semua modul berada di satu file (`main.py`)
   karena dilarang `import`. Jadi: ketik duluan masing-masing di file terpisah,
   baru digabung bergantian ke `main.py`. Jangan 4 orang edit `main.py` barengan —
   pasti bentrok (conflict).
2. **Jangan copy-paste buta.** Tiap orang WAJIB paham pointer modulnya, karena di
   video ada sesi bedah pointer **dan** live-edit modul milik teman.
3. **Commit sambil jalan, bukan di akhir.** Dosen menilai riwayat commit bertahap,
   minimal 2–3 commit per anggota. Commit di akhir sekaligus = nilai riwayat jelek.

---

## PEMBAGIAN PERAN HARI INI

| Orang | Modul | Peran tambahan hari ini |
|-------|-------|--------------------------|
| **Khaidir** | Modul 4 (Sorting + Laporan) | **Ketua repo** — bikin repository, invite dosen & anggota, merge/integrasi akhir |
| **Nia** | Modul 1 (Circular Linked List) | Penanggung jawab data master menu & uji katalog |
| **Suci** | Modul 2 (Queue VIP) | Penanggung jawab uji skenario VIP > Rp 50.000 |
| **Aisyah** | Modul 3 (Stack Undo + DLL Struk) | Penanggung jawab uji Undo & navigasi struk |

---

## TIMELINE 3 JAM

### FASE 0 — SETUP (menit 0–15) · **Khaidir sendiri, 3 orang mulai baca kode**

Khaidir kerjakan:
1. Buat repo **Private** di GitHub: `Strukdat-Kelompok3-WarkopWalikota`
2. Settings → Collaborators → invite **akun GitHub dosen** + 3 anggota
3. Push kerangka awal (header komentar + 4 slot kosong + README)

Sementara itu Nia, Suci, Aisyah: buka `PENJELASAN_KODE.md`, baca bagian modul
masing-masing. **Jangan menunggu repo jadi.**

### FASE 1 — KETIK PARALEL (menit 15–75) · **4 laptop jalan bersamaan**

Tiap orang bikin file sementara di laptop sendiri, ketik ulang section modulnya
dari `main.py`:

| Orang | File sementara | Yang diketik |
|-------|----------------|--------------|
| Nia | `draft_nia.py` | `NiaNodeMenu` + `NiaKatalogMenu` (seluruh method) |
| Suci | `draft_suci.py` | `SuciNodePesanan` + `SuciAntreanDapur` |
| Aisyah | `draft_aisyah.py` | `AisyahNodeStack` + `AisyahStackUndo` + `AisyahNodeStruk` + `AisyahRiwayatStruk` |
| Khaidir | `draft_khaidir.py` | `khaidir_format_rupiah()` + `KhaidirLaporanWarkop` + semua fungsi `warkop_*` (program utama) |

**Ketik ulang, bukan copy-paste.** Mengetik 150 baris butuh ± 40 menit dan
sekaligus bikin kalian hafal alur pointer untuk video nanti. Kalau waktu sangat
mepet, boleh salin lalu **telusuri ulang baris per baris sambil dibacakan**.

### FASE 2 — COMMIT ESTAFET (menit 75–105) · **urut, satu-satu**

Urutan commit penting karena `main.py` dibaca dari atas ke bawah. Ikuti urutan ini:

```
1) Nia      -> tempel section Modul 1   -> commit & push
2) Suci     -> pull -> tempel Modul 2   -> commit & push
3) Aisyah   -> pull -> tempel Modul 3   -> commit & push
4) Khaidir  -> pull -> tempel Modul 4 + program utama -> commit & push
```

Supaya tiap orang punya **3 commit**, pecah pekerjaan jadi tiga langkah kecil:

- **Commit 1:** class Node + konstruktor (`__init__`) saja
- **Commit 2:** method inti (tambah / enqueue / push / sort)
- **Commit 3:** method tampilan & penyempurnaan

Contoh pesan commit yang bagus (jangan "update" doang):

```
feat(modul1): tambah NiaNodeMenu dan konstruktor circular linked list
feat(modul1): implementasi nia_tambah_menu dan nia_cari_menu traversal melingkar
feat(modul1): tampilan katalog dan pengurangan stok real-time
feat(modul2): SuciNodePesanan dan pointer head-tail antrean dapur
feat(modul2): enqueue jalur VIP untuk belanja di atas Rp 50.000
feat(modul2): dequeue, peek, dan tampilan antrean
feat(modul3): stack manual push-pop untuk fitur undo item kasir
feat(modul3): doubly linked list riwayat struk dengan pointer prev-next
feat(modul3): navigasi struk maju mundur dan cetak struk
feat(modul4): insertion sort manual menu urut nama A-Z
feat(modul4): insertion sort omzet terbesar untuk rekap laporan
feat(modul4): file I/O laporan_warkop_walikota.txt dan integrasi menu CLI
docs: tabel pembagian tugas 4 anggota pada README
```

### FASE 3 — UJI BERSAMA (menit 105–120) · **1 laptop, 4 mata**

Jalankan skenario uji wajib di `SKENARIO_UJI` bawah. Kalau ada error, yang
membetulkan adalah pemilik modulnya (biar paham waktu ditanya dosen).

### FASE 4 — REKAM VIDEO (menit 120–165)

Buka `SCRIPT_VIDEO.md`. Latihan 1 kali tanpa rekam (5 menit), lalu rekam.
Jangan kejar sempurna — yang dinilai pemahaman pointer, bukan kefasihan bicara.

### FASE 5 — FINALISASI (menit 165–180)

- Pastikan `laporan_warkop_walikota.txt` hasil run terakhir ikut di-push
- Cek tabel pembagian tugas sudah ada di README
- Cek riwayat commit: Insights → Contributors, pastikan 4 nama muncul
- Upload link video (Drive/YouTube unlisted) ke README bagian bawah

---

## PERINTAH GIT YANG DIPAKAI (tempel saja)

**Khaidir — pertama kali bikin repo:**
```bash
mkdir Strukdat-Kelompok3-WarkopWalikota
cd Strukdat-Kelompok3-WarkopWalikota
git init
git branch -M main
# salin main.py dan README.md ke folder ini
git add .
git commit -m "chore: kerangka awal proyek dan README kelompok 3"
git remote add origin https://github.com/<username-khaidir>/Strukdat-Kelompok3-WarkopWalikota.git
git push -u origin main
```

**Anggota lain — pertama kali:**
```bash
git clone https://github.com/<username-khaidir>/Strukdat-Kelompok3-WarkopWalikota.git
cd Strukdat-Kelompok3-WarkopWalikota
git config user.name "Nama Lengkap Kamu"
git config user.email "email-github-kamu@example.com"
```

> ⚠️ `git config user.email` **wajib** diisi email yang sama dengan akun GitHub
> masing-masing. Kalau salah, commit-nya tidak terhitung atas nama kamu dan
> dosen akan mengira hanya 1 orang yang bekerja.

**Setiap kali mau commit (semua anggota):**
```bash
git pull origin main          # ambil versi terbaru DULU, selalu
# edit main.py bagian milikmu
python main.py                # tes dulu, jangan push kode error
git add main.py
git commit -m "feat(modulX): <deskripsi spesifik>"
git push origin main
```

**Kalau kena conflict:**
```bash
git pull origin main
# buka main.py, cari tanda <<<<<<< ======= >>>>>>>
# simpan KEDUA bagian (punyamu dan punya teman), hapus tanda-tandanya
git add main.py
git commit -m "fix: resolve conflict penggabungan modul"
git push origin main
```

---

## SKENARIO UJI WAJIB (jalankan sebelum rekam)

Jalankan `python main.py` lalu ikuti urutan ini — ini juga jadi alur demo di video:

| No | Input | Yang harus terjadi |
|----|-------|--------------------|
| 1 | `1` | Katalog tampil 4 menu, baris "Bukti circular: node terakhir -> Kopi Susu Gula Aren" |
| 2 | `2` → `Budi` → `104` → `2` | Kopi Susu ditambah, stok turun 10 → 8 (real-time) |
| 3 | `101` → `3` | Jalangkote masuk, stok 12 → 9 |
| 4 | `U` | Undo: Jalangkote keluar dari keranjang, stok balik ke 12 |
| 5 | `107` → `3` → `S` | Total Rp 84.000 → muncul **JALUR VIP** karena > Rp 50.000 |
| 6 | `2` → `Ani` → `102` → `1` → `S` | Total Rp 12.000 → masuk **JALUR REGULER** di belakang |
| 7 | `3` | Antrean: Budi (VIP) di HEAD, Ani (REG) di TAIL |
| 8 | `6` | Insertion Sort: Es Teh → Jalangkote → Kopi Susu → Pisang Epe (A–Z) |
| 9 | `5` → `P` → `N` → `K` | Navigasi struk mundur-maju, pointer prev/next tercetak |
| 10 | `4` | Dequeue: Budi selesai, head bergeser ke Ani |
| 11 | `7` | Rekap tampil + file `laporan_warkop_walikota.txt` terbentuk |

**Uji VIP memotong antrean** (penting, tunjukkan di video):
pesan dulu yang murah (Ani Rp 12.000), baru yang mahal (Budi Rp 72.000) —
Budi harus langsung lompat ke posisi 1.

---

## JEBAKAN YANG BIKIN NILAI GUGUR (cek sebelum push terakhir)

Jalankan pengecekan ini di terminal:

```bash
grep -n "import\|sorted(\|\.sort(\|collections\|queue\.Queue\|set()\|pop(0)" main.py
```

Hasil yang muncul **harus hanya baris komentar**. Kalau ada baris kode asli yang
muncul, segera perbaiki. Selain itu cek manual:

- [ ] Tidak ada class/method tanpa prefix nama panggilan
- [ ] Tidak ada `{}` dipakai sebagai dict (string kosong `""` dan list `[]` aman)
- [ ] Komentar pembagian modul masih ada di paling atas file
- [ ] Nama repo persis: `Strukdat-Kelompok3-WarkopWalikota`
- [ ] Repo **Private**, dosen sudah di-invite sebagai Collaborator
- [ ] Durasi video 5–7 menit, semua anggota on-cam
