---
name: maskonten-image
description: Cari atau bikin gambar untuk carousel MasKonten, dari stok gratis berlisensi jelas atau dari model gambar lewat OpenRouter, lalu samakan gayanya dengan brand. Pakai saat user bilang "cari gambar", "tambah foto", "generate gambar", "pakai foto", "butuh ilustrasi", atau saat bikin carousel dengan mode gambar aktif.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten Image

Menyediakan gambar untuk carousel dengan dua jalur: ambil dari stok gratis,
atau minta model gambar membuatnya.

## Urutan sumber, wajib diikuti

Selalu coba berurutan. Jangan lompat ke bawah sebelum yang atas benar benar
tidak ada hasil yang cocok.

1. **Unsplash** — sumber utama. Coba ini dulu, selalu.
2. **Wikimedia Commons** — untuk tokoh nyata, peristiwa, benda bersejarah,
   dan apa pun yang butuh sumber terverifikasi.
3. **Pexels** — cadangan kalau dua di atas kosong.

Baru setelah ketiganya gagal, tawarkan bikin gambar dengan model.

Alasannya bukan cuma soal gratis. Foto asli hampir selalu lebih dipercaya
pembaca daripada gambar buatan, dan lisensinya jelas hitam putih.

Cara teknis tiap sumber ada di `${CLAUDE_PLUGIN_ROOT}/shared/references/image-sources.md`.

## Aturan lisensi

- Catat sumber tiap gambar. Tulis ke `content/<slug>/SOURCES.md`.
- Cetak keterangan sumber di dalam slide untuk gambar dari Wikimedia Commons.
  Unsplash dan Pexels tidak mewajibkan, tapi tetap dicatat di `SOURCES.md`.
- **Jangan ambil gambar dari mesin pencari, media berita, atau media sosial.**
  Mencantumkan sumber bukan berarti dapat izin. Itu tetap pelanggaran.
- Perhatikan copyleft. Lisensi CC BY-SA menular ke slide yang memuatnya.
  Beri tahu user kalau ini terjadi, jangan diam diam.
- Foto yang memuat wajah orang nyata: aman untuk konten edukasi, tapi jangan
  disusun seolah orang itu mendukung produk user.

## Menyamakan gaya

Foto dari tiga sumber berbeda pasti warnanya berantakan. Samakan dulu, jangan
langsung ditempel:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/tone.py --in raw/ --out assets/ --mode duotone \
  --dark "#0e031a" --light "#f0c8ff"
```

Mode yang tersedia:

- `duotone`: dua warna, paling ampuh menyatukan foto dari mana mana
- `grayscale`: hitam putih, aman untuk gaya editorial
- `tint`: warna asli dipertahankan, cuma digeser sedikit ke arah warna brand

Ambil warna dari `brand/tokens.json`, jangan mengarang.

## Generate pakai model gambar

**Hanya jalan di Hermes.** Di Claude Code, jalur ini tidak tersedia. Kalau user
memintanya di Claude Code, katakan apa adanya lalu tawarkan jalur stok.

Sebelum generate:

1. Konfirmasi ke user, sebutkan modelnya dan perkiraan biayanya.
2. Kunci API dibaca dari variabel lingkungan `OPENROUTER_API_KEY`. Jangan
   pernah menulis kunci ke file di dalam repo, dan jangan menampilkannya di
   layar.
3. Kalau kunci tidak ada, beri tahu cara mengisinya, jangan diam saja gagal.

Daftar model dan cara memanggilnya ada di
`${CLAUDE_PLUGIN_ROOT}/shared/references/image-models.md`. Jangan menanam nama model di dalam file
ini, karena daftarnya berubah terus.

**Aturan isi gambar:**

- Jangan bikin gambar yang meniru orang nyata.
- Jangan bikin gambar yang terlihat seperti foto peristiwa nyata, apalagi untuk
  konten edukasi. Itu menyesatkan pembaca.
- Aman: latar abstrak, tekstur, ilustrasi, ikon, diagram.
- Tandai gambar buatan di `SOURCES.md` sebagai "dibuat dengan model", supaya
  user tahu mana yang bukan foto asli.

## Arsip aset

Tiap gambar yang dipakai dicatat ke `assets/archive.json`:

```json
[
  { "berkas": "img-kok.jpg", "sumber": "unsplash", "id": "photo-1708312604109",
    "lisensi": "Unsplash License", "dipakai": ["2026-08-05-mitos-kok"],
    "tanggal": "2026-08-03" }
]
```

Gunanya supaya tidak mengunduh berkas yang sama dua kali, dan supaya lisensinya
bisa ditelusuri belakangan.

**Tapi jangan menjadikan arsip sebagai sumber utama.** Sebelum mengambil dari
arsip, cari yang baru dulu. Pembaca cepat bosan melihat foto yang sama muncul
di banyak konten, dan itu bikin akun terasa malas. Arsip cuma jaring pengaman
saat pencarian gagal atau saat memang butuh gambar yang persis sama untuk seri
yang bersambung.

Kalau satu gambar sudah dipakai tiga kali, beri tahu user.

## Kalau gambar tidak ketemu

Jangan memaksa memakai foto yang tidak nyambung. Urutan penyelamatan:

1. Ganti kata kunci pencarian ke benda, bukan konsep. "raket" lebih mudah
   ketemu daripada "semangat berlatih".
2. Pakai foto suasana atau benda, bukan orang.
3. Ganti ke kartu tipografi: angka besar, kutipan, atau diagram buatan sendiri.
   Ini sering justru lebih bagus daripada foto stok yang dipaksakan.

## Masalah yang sering muncul

**Fotonya penuh logo merek lain.**
Buang. Lapangan olahraga dan acara resmi hampir selalu penuh papan sponsor.
Cari yang sudut pengambilannya rapat, atau potong bagian yang berlogo.

**Foto stok terlihat murah.**
Biasanya karena warnanya ramai dan senyumnya dibuat buat. Duotone plus potong
rapat biasanya menyelamatkan. Kalau tetap jelek, ganti ke tipografi.

**Resolusi terlalu kecil.**
Minimal 1400 piksel di sisi terpanjang untuk gambar yang mengisi setengah
kanvas. Di bawah itu akan pecah saat dicetak ke 1080x1350.
