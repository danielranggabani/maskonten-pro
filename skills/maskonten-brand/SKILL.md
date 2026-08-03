---
name: maskonten-brand
description: Membuat atau memperbarui identitas visual dan suara brand MasKonten, termasuk palet warna, pasangan font, varian logo, dan aturan bahasa. Pakai saat user bilang "ganti warna brand", "bikin palet", "pilih font", "atur logo", "belum punya branding", "perbarui data brand", atau saat file brand masih berisi TODO.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Brand

Mengisi bagian brand yang masih kosong, atau mengubah yang sudah ada, tanpa
mengulang wawancara dari nol.

## Langkah 1: lihat yang sudah ada

Baca `brand/brand.md`, `brand/voice.md`, `brand/tokens.json`, dan isi
`brand/logo/`. Tampilkan ringkasnya ke user, tandai yang masih `TODO`.

Kalau `brand/brand.md` belum ada sama sekali, arahkan ke `/maskonten-setup`.

## Langkah 2: tanya apa yang mau diubah

Tawarkan pilihan, jangan menebak:

1. Warna
2. Font
3. Logo
4. Suara dan kata terlarang
5. Data bisnis (nama, audiens, tujuan)

## Bikin palet dari nol

Kalau user tidak punya warna sama sekali:

**Kalau ada logo**, ambil warna dominannya:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/palette.py brand/logo/logo.png
```

Skrip itu mengeluarkan warna paling sering muncul beserta kode hex.

**Kalau tidak ada logo**, pilih berdasarkan bidang usaha dan tujuan. Tawarkan
tiga arah, jangan langsung satu:

- satu yang aman dan netral
- satu yang berani dan mencolok
- satu yang lembut

Susunan palet yang cukup untuk carousel, jangan lebih:

| Peran | Kegunaan |
|---|---|
| Latar | warna dasar kanvas |
| Tinta | warna teks utama |
| Aksen | satu warna, untuk penekanan |
| Redup | teks pendukung, garis |

Empat sudah cukup. Palet dengan enam warna atau lebih hampir selalu berakhir
berantakan di tangan pemakai.

**Wajib diperiksa:** kontras teks terhadap latar. Teks utama minimal rasio 4,5
banding 1. Kalau aksennya terlalu terang untuk teks, pakai aksen itu hanya
sebagai bidang atau garis, jangan untuk huruf kecil.

## Pilih font

Aturan: **maksimal dua keluarga font.** Satu juga cukup dan sering lebih rapi.

Hanya pakai font berlisensi terbuka, misalnya dari Google Fonts. Jangan
memaketkan font berbayar.

Pasangan yang aman untuk carousel edukasi:

- Satu font tebal untuk judul, satu font sama dengan bobot sedang untuk isi
- Kalau mau kontras: satu serif untuk judul, satu sans untuk isi

Tetapkan juga skalanya, dan simpan ke `tokens.json`, bukan cuma disebut di
markdown.

## Varian logo

Buat tiga varian dari logo user supaya bisa dipakai di latar mana pun:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/logo-variants.py brand/logo/logo.png
```

Hasilnya: versi asli, versi putih, versi satu warna aksen. Semua dipotong ke
kotak isi supaya tidak ada ruang kosong tersembunyi.

Kalau logonya kecil, beri tahu user. Logo di bawah 600 piksel akan pecah kalau
dipajang besar. Untuk lencana kecil di sudut, resolusi rendah masih aman.

## Suara dan kata terlarang

Isi `brand/voice.md`:

- sapaan yang dipakai
- panjang kalimat yang disukai
- lima kata yang sering dipakai brand ini
- kata dan klaim yang dilarang
- contoh satu paragraf yang benar, dan satu yang salah

Bagian contoh itu yang paling berguna. Aturan abstrak sering diabaikan, contoh
nyata tidak.

## Langkah terakhir

Tulis ulang `tokens.json` dengan bentuk ini:

```json
{
  "color": {
    "bg": "#ffffff",
    "ink": "#101014",
    "accent": "#a830eb",
    "muted": "#7b7482"
  },
  "font": {
    "display": "Inter",
    "body": "Inter",
    "weights": [400, 600, 800]
  },
  "scale": { "h1": 92, "h2": 64, "body": 34, "caption": 22 },
  "radius": 24,
  "margin": 76
}
```

Kalau warna atau font berubah padahal sudah ada gaya tersimpan, ingatkan user
bahwa gaya lama masih memakai warna lama, dan tawarkan memperbarui gaya lewat
`/maskonten-style`.

## Masalah yang sering muncul

**User mengirim banyak warna sekaligus.**
Pilih empat, jelaskan perannya. Sisanya simpan di `brand.md` sebagai cadangan.

**Warna brand-nya sulit dibaca.**
Jangan diganti diam diam. Jelaskan masalah kontrasnya, lalu tawarkan
memakainya sebagai bidang atau aksen, dengan teks memakai warna lain.

**Logonya file JPG berlatar putih.**
Latar putihnya akan kelihatan di slide gelap. Tawarkan menghapus latarnya,
atau minta file PNG berlatar transparan.
