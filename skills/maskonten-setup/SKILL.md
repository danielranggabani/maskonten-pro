---
name: maskonten-setup
description: Wawancara awal MasKonten untuk menyiapkan folder kerja, data brand, warna, font, dan logo sebelum bikin carousel. Pakai saat user bilang "setup maskonten", "mulai maskonten", "atur brand", "setup carousel", "inisialisasi konten", atau saat skill MasKonten lain menemukan brand/brand.md belum ada.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Setup

Menyiapkan satu tempat kerja berisi identitas brand user, supaya semua carousel
setelah ini konsisten tanpa user perlu menjelaskan ulang.

## Aturan utama

1. **Jangan tanya semuanya sekaligus.** Maksimal 4 pertanyaan per giliran.
   Kalau tool `AskUserQuestion` tersedia, pakai itu. Kalau tidak, tulis
   pertanyaan bernomor dan tunggu jawaban.
2. **Jangan mengarang isian.** Yang belum dijawab ditulis `TODO` di file,
   bukan ditebak. Skill lain membaca `TODO` sebagai "belum ada", dan akan
   bertanya lagi saat dibutuhkan.
3. **Bahasa ditanya paling awal**, bawaannya Inggris. Setelah dipilih, semua
   berkas, pertanyaan, dan isi konten memakai bahasa itu.
4. **Jangan buat file di luar folder kerja** yang sudah disepakati di Langkah 1.

## Langkah 1: bahasa dan folder kerja

Dua pertanyaan pertama, sebelum apa pun yang lain.

**Bahasa.** Tanya duluan:

> Which language should everything be in? English or Bahasa Indonesia?

Bawaannya **English** kalau user tidak menjawab atau menjawab "terserah".
Pilihan ini menentukan bahasa seluruh berkas, pertanyaan berikutnya, dan isi
carousel. Simpan ke `.maskonten/state.json` sebagai `lang`, isinya `en` atau
`id`. Setelah dipilih, langsung ganti bahasa pertanyaan berikutnya.

**Folder kerja.** Baru setelah itu:

> Mau saya buat folder baru untuk konten kamu, atau pakai folder yang sekarang?

- Kalau **folder baru**: tanya namanya, default `maskonten/`. Buat foldernya.
- Kalau **folder sekarang**: pakai direktori kerja saat ini.

Simpan pilihan itu. Semua jalur di bawah relatif terhadap folder kerja ini.

## Langkah 2: wawancara

Empat blok. Tanya blok berikutnya hanya setelah blok sebelumnya dijawab.

### Blok A, bisnis

1. Nama brand atau akun.
2. Jualan atau bahas apa, dan buat siapa.
3. Tujuan utama konten: jangkauan baru, interaksi, DM masuk, atau penjualan.
4. Platform utama: Instagram, TikTok, LinkedIn, atau lainnya.

### Blok B, suara

5. Gaya bahasa: santai, formal, atau campur.
6. Sapaan: "aku/kamu", "saya/Anda", atau tanpa sapaan.
7. Kata atau klaim yang dilarang. Contoh yang biasa dilarang: "nomor 1",
   "terbaik", "dijamin", "pasti untung".

### Blok C, visual

8. Punya warna brand? Minta kode hex. Kalau tidak punya, tulis `TODO` dan
   beri tahu bahwa `/maskonten-brand` bisa membuatkan palet.
9. Punya logo?
   - Kalau ada file: minta user menaruhnya di `brand/logo/` lalu konfirmasi.
   - Kalau user mengirim gambar langsung ke chat: simpan ke `brand/logo/`.
   - Kalau tidak ada: tulis `TODO`, jangan bikin logo sendiri kecuali diminta.
10. Punya panduan brand (font, aturan warna)? Kalau tidak ada, catat bahwa
    panduannya akan dibuat di `/maskonten-brand`.

### Blok D, operasional

11. Berapa konten per minggu.
12. Ada target angka? Boleh dilewati.

## Langkah 3: tulis file

Buat struktur ini di folder kerja:

```
brand/
├── brand.md          # hasil wawancara, sumber kebenaran
├── voice.md          # gaya bahasa dan larangan kata
├── tokens.json       # warna dan font, dibaca oleh skrip
└── logo/             # file logo user
style/                # kosong dulu, diisi oleh /maskonten-style
plan/
content/
.maskonten/
├── config.json
└── state.json
```

Isi `brand/brand.md` memakai kerangka di
`${CLAUDE_PLUGIN_ROOT}/shared/templates/brand-template.md`.

Isi `.maskonten/state.json`:

```json
{
  "schema": 1,
  "lang": "en",
  "brand_ready": true,
  "styles": [],
  "default_style": null,
  "updated": "YYYY-MM-DD"
}
```

Isi `.maskonten/config.json`:

```json
{
  "canvas": { "w": 1080, "h": 1350 },
  "slides_default": 8,
  "image_mode": "none",
  "image_sources": ["unsplash", "wikimedia", "pexels"],
  "output_dir": "content"
}
```

`image_mode` diisi `none` di paket Lite. Paket Pro mengubahnya lewat
`/maskonten-image`.

## Langkah 4: tutup dengan arahan

Setelah file tersimpan, tampilkan ringkasan singkat (nama brand, tujuan,
warna, status logo) lalu sebutkan langkah berikutnya:

> Selanjutnya jalankan `/maskonten-style` untuk bikin dan memilih gaya visual.

Jangan langsung membuat carousel di sini.

## Kalau setup sudah pernah dijalankan

Kalau `brand/brand.md` sudah ada, jangan menimpa. Tampilkan isinya, lalu tanya:

> Mau perbarui bagian tertentu, atau mulai brand baru di folder lain?

Perubahan sebagian diarahkan ke `/maskonten-brand`.

## Masalah yang sering muncul

**User tidak punya warna dan logo.**
Itu wajar. Tulis `TODO`, lanjutkan setup, dan katakan `/maskonten-brand` bisa
menyusun palet dan pasangan font dari nol.

**User menjawab singkat sekali, misal "jualan baju".**
Gali satu tingkat saja: untuk siapa, dan apa bedanya dari toko sebelah. Cukup
dua pertanyaan lanjutan, jangan menginterogasi.

**User minta langsung bikin konten.**
Buat satu carousel contoh dengan gaya bawaan, lalu tetap sarankan setup singkat
supaya konten berikutnya konsisten. Jangan menolak mengerjakan.
