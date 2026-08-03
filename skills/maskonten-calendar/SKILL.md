---
name: maskonten-calendar
description: Membuat halaman kalender konten berbentuk HTML yang bisa dibuka di peramban, lengkap dengan status tiap konten, lalu diekspor ke CSV, ICS, atau PDF. Pakai saat user bilang "bikin kalender", "lihat jadwal", "kalender konten", "ekspor jadwal", "masukin ke google calendar", atau ingin melihat rencana dalam bentuk bulanan.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten Calendar

Mengubah rencana konten jadi kalender yang bisa dilihat, bukan cuma tabel
markdown.

**Hasil utamanya HTML.** Ekspor ke format lain menyusul dari situ.

## Langkah 1: kumpulkan bahan

Baca `plan/*.md`. Yang dicari: kolom tanggal, judul, pilar, jenis konten, dan
status.

Cocokkan dengan isi `content/`. Kalau ada folder `content/<tanggal>-<slug>/`
yang sudah berisi `output/`, berarti konten itu sudah dibuat.

Status yang dipakai:

| Status | Artinya |
|---|---|
| rencana | baru ada di rencana |
| draf | slides.html sudah ada, PNG belum |
| siap | PNG sudah ada, belum diposting |
| tayang | sudah diposting, ditandai user |

Kalau user belum pernah menandai apa pun sebagai tayang, jangan menebak.

## Langkah 2: bikin HTML

Salin `${CLAUDE_PLUGIN_ROOT}/shared/templates/calendar-template.html`, isi datanya.

Yang harus ada di halaman itu:

- judul bulan dan nama brand
- kisi tujuh kolom, Senin sampai Minggu
- tiap kotak tanggal berisi kartu konten: judul, pilar, jenis, status
- warna status yang konsisten, ambil dari `brand/tokens.json`
- ringkasan di atas: jumlah konten, sebaran pilar, berapa yang sudah siap
- tanggal kosong tetap ditampilkan, jangan dilewati

Simpan ke `plan/kalender-YYYY-MM.html`.

Buka dan periksa hasilnya sebelum diserahkan. Kalau bulannya mulai hari Kamis,
kotak Senin sampai Rabu harus kosong, bukan bergeser.

## Langkah 3: ekspor

Tawarkan, jangan langsung menjalankan semuanya.

**Ke kalender ponsel dan Google Calendar:**

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export.py ics plan/2026-08.md --out plan/2026-08.ics
```

Impor lewat menu impor di Google Calendar. Tiap konten jadi acara sehari penuh.

**Ke spreadsheet:**

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export.py csv plan/2026-08.md --out plan/2026-08.csv
```

Disimpan dengan BOM supaya Excel membaca huruf beraksen dengan benar.

**Ke PDF, untuk dikirim ke klien atau dicetak:**

```bash
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export-pdf.mjs plan/kalender-2026-08.html \
  plan/kalender-2026-08.pdf A4-landscape
```

Kalender pakai melintang, hampir selalu lebih enak dibaca.

## Langkah 4: laporkan

Sebutkan:

- berapa konten di bulan itu, berapa yang sudah siap
- tanggal yang masih kosong
- pilar yang menumpuk di satu minggu
- berkas apa saja yang dihasilkan

Kalau ada tiga hari berturut turut tanpa konten, sebutkan. Jeda panjang lebih
berpengaruh ke jangkauan daripada mutu satu konten.

## Mengubah jadwal

Kalau user minta menggeser tanggal:

1. Ubah `plan/*.md` lebih dulu, itu sumber kebenarannya
2. Bikin ulang HTML-nya
3. Bikin ulang ekspor yang sudah pernah dibuat

Jangan mengedit HTML-nya langsung. Nanti markdown dan HTML jadi berbeda isi.

## Masalah yang sering muncul

**Tanggal di rencana formatnya campur aduk.**
`export.py ics` mengenali beberapa format: 2026-08-05, 05-08-2026, 05/08/2026,
dan 5 Agustus 2026. Kalau ada yang tidak terbaca, baris itu dilewati dan
disebutkan. Rapikan di markdown, jangan di skrip.

**Konten tidak muncul di kalender.**
Biasanya kolom tanggalnya tidak bernama "Tanggal" atau "Date". Skrip mencari
nama kolom itu.

**User minta kalender setahun.**
Buat per bulan, dua belas berkas. Kalender setahun dalam satu halaman terlalu
kecil untuk dibaca.
