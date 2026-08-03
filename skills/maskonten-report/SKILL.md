---
name: maskonten-report
description: Membuat laporan performa konten berbentuk halaman HTML yang bisa dibuka di peramban, lalu diekspor ke PDF atau CSV untuk dikirim ke klien atau atasan. Pakai saat user bilang "bikin laporan", "report bulanan", "ekspor pdf", "laporan buat klien", "rekap performa", atau setelah analisis KPI selesai.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten Report

Mengubah data dan analisis jadi laporan yang bisa dikirim ke orang lain.

**Hasil utamanya HTML.** PDF dan CSV dibuat dari situ.

Bedanya dengan `/maskonten-kpi`: KPI menganalisis dan mengubah rencana, laporan
menyajikan hasilnya untuk dibaca orang yang tidak ikut mengerjakan.

## Langkah 1: kumpulkan bahan

- `report/*-data.csv` untuk angka mentah
- `report/*-analisis.md` untuk temuan dari `/maskonten-kpi`
- `plan/*.md` untuk rencana yang dijalankan
- `content/*/output/` untuk gambar konten teratas
- `brand/tokens.json` untuk warna dan font

Kalau belum ada analisis, jalankan `/maskonten-kpi` dulu. Laporan tanpa
analisis cuma jadi tumpukan angka.

## Langkah 2: tanya siapa pembacanya

Pertanyaannya satu:

> Laporan ini buat siapa? Buat kamu sendiri, buat klien, atau buat atasan?

Jawabannya mengubah isinya:

| Pembaca | Yang ditonjolkan |
|---|---|
| Diri sendiri | angka mentah, semua konten, catatan teknis |
| Klien | hasil, contoh konten terbaik, rencana berikutnya |
| Atasan | ringkasan satu halaman, tren, keputusan yang diminta |

Untuk klien dan atasan, taruh kesimpulan di **halaman pertama**, bukan di
akhir. Kebanyakan orang cuma membaca halaman pertama.

## Langkah 3: bikin HTML

Salin `${CLAUDE_PLUGIN_ROOT}/shared/templates/report-template.html`.

Susunannya:

1. **Kepala** — nama brand, periode, tanggal dibuat
2. **Ringkasan** — empat sampai enam angka besar beserta perubahannya dari
   periode sebelumnya
3. **Tiga yang menang** — judul, gambarnya, dan angkanya
4. **Tiga yang tertinggal** — apa adanya, tanpa menyalahkan
5. **Pola yang terlihat** — apa yang berulang
6. **Rencana periode berikutnya** — perubahan konkret
7. **Tabel semua konten** — lengkap, buat yang mau memeriksa sendiri
8. **Catatan** — batasan data, apa yang belum bisa disimpulkan

Perubahan angka ditulis lengkap: **dari berapa, ke berapa, naik berapa persen**.
Menulis "naik 40 persen" tanpa angka awal itu menyesatkan, apalagi kalau angka
awalnya kecil.

Simpan ke `report/laporan-YYYY-MM.html`.

## Langkah 4: ekspor

```bash
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export-pdf.mjs report/laporan-2026-08.html \
  report/laporan-2026-08.pdf A4
```

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export.py csv report/2026-w31-analisis.md \
  --out report/2026-w31.csv --index 0
```

`--index` menentukan tabel ke berapa yang diambil, mulai dari 0. Skrip
memberi tahu ada berapa tabel di berkas itu.

Kalau ingin melampirkan carousel terbaik sebagai PDF terpisah:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/export.py pdf content/<slug>/output \
  --out report/lampiran-<slug>.pdf
```

## Aturan kejujuran

Ini bagian yang paling gampang bikin masalah, karena laporan dibaca orang yang
membayar.

- Ikuti batas di `${CLAUDE_PLUGIN_ROOT}/shared/references/kpi-formulas.md`. Di bawah 10 konten,
  tulis "indikasi awal", jangan menyimpulkan sebab akibat.
- Tulis periodenya jelas. Membandingkan dua minggu dengan empat minggu itu
  tidak sah.
- Kalau ada satu konten yang meledak jauh, keluarkan dari rata rata dan bahas
  terpisah. Jangan dipakai menaikkan angka rata rata laporan.
- Jangan menyembunyikan yang turun. Bagian "tiga yang tertinggal" wajib ada,
  walau laporannya untuk klien.
- Jangan menjanjikan hasil periode depan. Boleh menargetkan, tidak boleh
  menjanjikan.

Laporan yang jujur lebih mudah dipertahankan saat ditanya, dan itu yang bikin
klien bertahan.

## Masalah yang sering muncul

**Datanya cuma seminggu.**
Tetap buat, tapi tulis di bagian catatan bahwa satu minggu belum bisa jadi
dasar keputusan. Sarankan laporan bulanan.

**Klien minta hanya angka yang bagus.**
Buat laporan yang menonjolkan kemenangan di halaman depan, tapi jangan hapus
bagian yang turun. Pindahkan ke belakang kalau perlu.

**PDF terpotong di tengah bagian.**
Tambahkan `page-break-inside: avoid` pada kartu di templatenya.

**Gambar tidak muncul di PDF.**
Jalur gambarnya relatif terhadap berkas HTML. Pakai jalur relatif yang benar,
atau salin gambarnya ke sebelah berkas HTML.
