---
name: maskonten-caption
description: Menulis caption, hook alternatif, dan tagar untuk carousel yang sudah jadi, mengikuti gaya bahasa brand. Pakai saat user bilang "bikin caption", "tulis keterangan", "hashtag", "buat deskripsi postingan", "hook lain dong", atau setelah sebuah carousel selesai dirender.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten Caption

Menulis teks pendamping carousel. Yang menentukan orang berhenti bukan cuma
gambar, tapi baris pertama caption.

## Langkah 1: baca konteks

- `brand/voice.md` untuk sapaan, panjang kalimat, dan kata terlarang
- `content/<slug>/slides.html` untuk isi carousel yang mau ditemani
- `brand/brand.md` untuk tujuan konten

Jangan menulis caption yang mengulang isi slide kata per kata. Caption itu
pintu masuk, bukan ringkasan.

## Susunan caption

1. **Baris pertama.** Ini yang kelihatan sebelum tombol "selengkapnya".
   Maksimal sekitar 8 kata. Harus berdiri sendiri.
2. **Dua sampai empat baris isi.** Perluas satu gagasan dari carousel, bukan
   semuanya.
3. **Satu ajakan.** Pilih satu saja: simpan, komentar dengan kata tertentu,
   bagikan ke teman, atau ikuti akun. Dua ajakan sekaligus melemahkan keduanya.
4. **Tagar.** Taruh di paling bawah, dipisah satu baris kosong.

## Aturan menulis baris pertama

Pola lengkapnya ada di `${CLAUDE_PLUGIN_ROOT}/shared/references/hooks.md`, termasuk pola khusus per
jenis konten. Ambil polanya, isi dengan bahan nyata dari topik user.

Yang biasanya jalan:

- angka spesifik: "40 tahun tanpa satu pun emas"
- pembalikan dugaan: "raket mahal gak bikin smash lebih keras"
- pertanyaan yang jawabannya tidak jelas: "kenapa kok melambat secepat itu"
- pengakuan: "aku salah soal ini selama tiga tahun"

Yang jarang jalan:

- "Simak sampai habis"
- "Yuk simak tips berikut ini"
- basa basi sapaan sebelum masuk isi

Buat **tiga pilihan** baris pertama, jangan satu. Biarkan user memilih.

## Tagar

- 5 sampai 12 saja. Lebih dari itu tidak menambah jangkauan dan bikin caption
  terlihat murah.
- Campur tiga lapis: umum besar, menengah spesifik, dan yang khas brand.
- Jangan pakai tagar yang tidak nyambung isinya.
- Jangan pakai tagar yang lagi diblokir platform.

## Bahasa

Ikuti bahasa user. Kalau user butuh dua bahasa, tulis dua versi terpisah,
jangan dicampur dalam satu caption.

## Simpan

Tulis ke `content/<slug>/caption.md`:

```markdown
## Pilihan baris pertama
1. ...
2. ...
3. ...

## Caption
...

## Tagar
...

## Catatan
hal yang perlu dicek user sebelum posting
```

## Masalah yang sering muncul

**Caption terlalu panjang.**
Potong. Untuk carousel, caption pendek biasanya lebih baik karena isinya sudah
ada di gambar.

**Ajakannya terlalu banyak.**
Pilih satu sesuai tujuan konten di rencana. Kalau tujuannya simpan, jangan
sekalian minta komentar.

**User minta caption yang menjual keras.**
Kerjakan, tapi ingatkan bahwa untuk akun edukasi, jualan keras di tiap konten
menurunkan jangkauan. Sarankan porsi satu dari lima.
