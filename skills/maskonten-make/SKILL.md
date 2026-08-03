---
name: maskonten-make
description: Bikin satu carousel jadi, dari topik sampai file PNG siap posting, memakai gaya brand yang sudah tersimpan. Pakai saat user bilang "bikin carousel", "buat konten", "bikin slide", "jadikan carousel", menyebut topik yang mau dibahas, atau mengambil satu baris dari rencana konten.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Make

Mengubah satu topik jadi carousel lengkap: teks, tata letak, render, dan
pemeriksaan mutu.

## Langkah 1: baca konteks

Baca berurutan, jangan tanya yang sudah ada jawabannya:

1. `.maskonten/state.json` untuk gaya yang tersedia dan gaya bawaan
2. `style/<id>/STYLE.md` untuk aturan visual
3. `style/<id>/template.html` untuk kerangka
4. `brand/voice.md` untuk gaya bahasa dan kata terlarang
5. `.maskonten/config.json` untuk kanvas dan mode gambar

Kalau belum ada gaya sama sekali, jalankan `/maskonten-style` dulu.
Kalau ada lebih dari satu gaya dan user tidak menyebut, pakai gaya bawaan dan
sebutkan gaya mana yang dipakai.

## Langkah 2: tetapkan jenis kontennya

Baca `${CLAUDE_PLUGIN_ROOT}/shared/references/content-types.md`. Ada dua belas jenis, dan susunan
slidenya berbeda beda: edukasi, bantah mitos, promo, peluncuran, cerita brand,
testimoni, perbandingan, tutorial, data, listicle, tanya jawab, di balik layar.

Kalau user tidak menyebut, tebak dari topiknya lalu konfirmasi satu kalimat:

> Saya buat sebagai konten {jenis}, ya?

Jangan memaksakan susunan edukasi untuk semua topik. Konten promo yang disusun
seperti materi kuliah tidak akan menjual apa pun.

## Langkah 3: putuskan isi

Kamu yang menyusun teksnya. Jangan menunggu user mendikte kalimat.

**Jumlah slide.** Default 8. Rentang wajar 6 sampai 12. Slide yang isinya
memaksa berarti topiknya harus dipecah jadi dua konten.

**Susunan yang terbukti jalan untuk konten edukasi:**

1. Sampul: satu pernyataan yang bikin orang berhenti
2. Kenapa ini penting, atau salahnya orang di mana
3 sampai n-2. Isi, satu gagasan satu slide
n-1. Rangkuman atau kesimpulan
n. Penutup, ajakan menyimpan atau mengikuti

**Sampul.** Ambil polanya dari `${CLAUDE_PLUGIN_ROOT}/shared/references/hooks.md`, jangan mengarang
dari nol. Buat **dua versi sampul** dengan pola yang jauh berbeda, simpan
dua duanya sebagai `output/01-a.png` dan `output/01-b.png`. User memilih mana
yang dipakai, dan catatnya berguna saat menganalisis hasil nanti.

**Aturan menulis** ada di `${CLAUDE_PLUGIN_ROOT}/shared/references/copywriting.md`. Yang wajib:

- Satu slide satu gagasan. Kalau ada dua, pecah.
- Angka spesifik mengalahkan kata sifat. "40 tahun tanpa emas" lebih kuat
  daripada "sudah lama sekali".
- Slide penutup tiap bagian sebaiknya memancing slide berikutnya.
- Jangan pakai kata yang dilarang di `brand/voice.md`.
- Jangan mengarang angka, tanggal, nama orang, atau klaim penelitian. Kalau
  butuh angka dan tidak tahu, tulis pertanyaannya ke user atau ganti sudut.

## Langkah 4: susun HTML

Salin `style/<id>/template.html`, isi dengan teks yang sudah disusun.

Boleh dimodifikasi: posisi, jumlah butir, ukuran huruf, tukar susunan kartu,
tambah bentuk pembantu.

Jangan diubah: palet warna, keluarga font, bentuk sudut, posisi logo, dan rasa
umum gaya itu. Itu yang bikin akun terlihat konsisten.

Kalau topiknya menuntut perubahan warna atau font, berhenti dan tawarkan bikin
gaya baru lewat `/maskonten-style`.

## Langkah 5: gambar

Baca `image_mode` di `.maskonten/config.json`.

- `none`: carousel tanpa foto. Pakai tipografi, bidang warna, diagram SVG
  buatan sendiri. Ini bawaan paket Lite dan hasilnya tetap bagus.
- selain `none`: serahkan pemilihan gambar ke `/maskonten-image`, lalu pasang
  hasilnya. Setiap gambar wajib punya keterangan sumber di dalam slide.

## Langkah 6: render dan periksa

```bash
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/render.mjs content/<slug>/slides.html content/<slug>/output 8
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/check-layout.mjs content/<slug>/slides.html p1
```

Jalankan pemeriksa untuk **semua** slide, bukan cuma satu. Yang harus nol:

- elemen keluar kanvas
- teks bertabrakan dengan teks lain
- teks tertutup logo

Tabrakan yang boleh: keterangan sumber di atas foto, dan lapisan gelap di atas
foto. Itu memang desainnya.

Kalau ada yang meluber, perbaiki lalu render ulang. Jangan menyerahkan hasil
yang belum lolos.

## Langkah 7: serahkan

Struktur hasil:

```
content/2026-08-05-mitos-kok/
├── slides.html
├── output/01.png ... 08.png
├── caption.md        # kalau /maskonten-caption dijalankan
└── SOURCES.md        # kalau ada gambar dari luar
```

Laporkan ke user: jumlah slide, gaya yang dipakai, hasil pemeriksaan, dan
hal yang perlu dia cek sendiri, misalnya angka yang perlu diverifikasi.

## Mengerjakan banyak sekaligus

Kalau user minta beberapa konten dari rencana sekaligus:

1. Tampilkan daftarnya lebih dulu, minta konfirmasi.
2. Buat daftar tugas, satu konten satu tugas, supaya progresnya kelihatan.
3. Kerjakan berurutan, jangan sekaligus. Tiap konten diselesaikan penuh
   termasuk pemeriksaan tata letak, baru lanjut berikutnya.
4. Laporkan sekali di akhir: berapa jadi, berapa gagal, apa sebabnya.

Batas wajar sekali jalan: **lima konten.** Lebih dari itu, mutu tulisannya
turun karena topiknya mulai tercampur. Tawarkan dipecah jadi dua putaran.

## Masalah yang sering muncul

**Teks meluber ke bawah kanvas.**
Kurangi kalimatnya dulu, jangan langsung mengecilkan huruf. Kalau tetap
panjang, pecah jadi dua slide.

**Slide terasa kosong di bawah.**
Tambah satu butir isi, atau naikkan blok teks dan besarkan judul. Jangan
menambah hiasan tanpa makna.

**User minta 20 slide.**
Boleh, tapi ingatkan bahwa carousel panjang biasanya ditinggal di tengah.
Tawarkan pecah jadi dua konten berseri.

**Topiknya butuh data yang kamu tidak punya.**
Tanya user, atau ganti sudut ke yang bisa dijelaskan tanpa data itu. Jangan
menambal dengan angka karangan.
