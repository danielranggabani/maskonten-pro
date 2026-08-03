---
name: maskonten-style
description: Bikin dan pilih gaya visual carousel MasKonten lewat fase uji, lalu simpan sebagai template yang bisa dipakai ulang. Pakai saat user bilang "bikin style", "uji gaya", "generate cover", "pilih tampilan carousel", "tambah style baru", atau saat mau bikin konten tapi folder style masih kosong.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Style

Menghasilkan beberapa cover dengan topik sama tapi tampilan berbeda, supaya user
memilih mana yang cocok. Yang dipilih disimpan jadi template dan dipakai ulang.

## Prinsip

**Gaya itu tidak dikunci mati.** Satu brand boleh punya banyak gaya. Kalau user
minta gaya baru, buat gaya baru, jangan menolak dan jangan menimpa yang lama.
Yang lama tetap tersimpan dan tetap bisa dipilih.

Saat memakai gaya yang sudah ada:

- **Teks bebas kamu tulis sendiri.** Judul, isi, urutan argumen, panjang
  kalimat, semuanya kamu yang susun sesuai topik.
- **Tata letak boleh dimodifikasi wajar.** Geser posisi, ganti jumlah butir,
  tukar kartu jadi daftar, sesuaikan ukuran huruf supaya muat.
- **Yang harus tetap:** palet warna, keluarga font, bentuk sudut, gaya kartu,
  posisi logo, dan rasa umumnya. Orang harus langsung tahu ini akun yang sama.

Kalau perubahannya sudah menyentuh warna atau font, itu bukan modifikasi lagi.
Tawarkan bikin gaya baru.

## Langkah 1: baca konteks

Baca dulu, jangan bertanya hal yang sudah ada jawabannya:

- `brand/brand.md`, `brand/voice.md`, `brand/tokens.json`
- `.maskonten/state.json` untuk daftar gaya yang sudah ada
- `brand/logo/` untuk logo

Kalau `brand/brand.md` belum ada, jalankan `/maskonten-setup` dulu.

## Langkah 2: konfirmasi ke user

Tanya tiga hal sekaligus:

1. Berapa cover yang mau dibuat? Default **10**.
2. Topik ujinya apa? Kalau user tidak punya, ambil satu topik nyata dari
   bidangnya dan tawarkan.
3. Ada gaya yang dihindari? Misal terlalu ramai, terlalu gelap, terlalu formal.

## Langkah 3: bikin covernya

Baca `${CLAUDE_PLUGIN_ROOT}/shared/references/style-archetypes.md`. Ambil arketipe sebanyak jumlah
yang diminta, satu arketipe satu cover. Topiknya sama persis untuk semua cover,
supaya yang dibandingkan benar benar tampilannya.

Aturan produksi:

- Kanvas 1080x1350, satu file HTML berisi semua cover sebagai `<section>`
  terpisah dengan `id` p1, p2, dan seterusnya.
- Pakai warna dari `brand/tokens.json`. Kalau kosong, pilih palet yang masuk
  akal dan katakan itu sementara.
- Maksimal dua keluarga font. Kalau ragu, satu saja.
- Logo dipasang di tiap cover, ukuran wajar, jangan menutupi teks.
- Jalankan render dan pemeriksa tata letak sebelum menyerahkan hasil:

```bash
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/render.mjs style/_uji/covers.html style/_uji/out 10
node ${CLAUDE_PLUGIN_ROOT}/shared/scripts/check-layout.mjs style/_uji/covers.html p1
```

Kalau pemeriksa menemukan elemen keluar kanvas, perbaiki dulu. Jangan
menyerahkan hasil yang tabrakan.

## Langkah 4: minta user memilih

Tampilkan hasilnya, lalu tanya:

> Nomor berapa yang paling cocok? Boleh pilih lebih dari satu, dan boleh
> sebut alasannya supaya saya catat.

Alasan itu penting. Simpan apa adanya.

## Langkah 5: simpan jadi gaya

Untuk tiap gaya yang dipilih, buat foldernya:

```
style/
└── 01-editorial-terang/
    ├── template.html      # kerangka siap pakai, isi teks diganti nanti
    ├── STYLE.md           # aturan singkat gaya ini
    ├── cover.png          # contoh hasil
    └── notes.md           # kenapa dipilih, kapan dipakai
```

`STYLE.md` wajib memuat, dalam bentuk padat:

- kode warna yang dipakai dan untuk apa
- nama font dan bobotnya
- ukuran huruf judul, isi, dan keterangan
- margin, jari jari sudut, aturan bayangan
- posisi logo
- tiga hal yang tidak boleh dilakukan di gaya ini

Tulis singkat. Ini file yang dibaca model yang lebih murah, jadi bahasanya
harus langsung perintah, bukan penjelasan panjang.

Catat yang tidak dipilih di `style/rejected.md` beserta alasannya. Itu mencegah
gaya yang sama diusulkan lagi nanti.

Perbarui `.maskonten/state.json`:

```json
{
  "styles": [
    { "id": "01-editorial-terang", "name": "Editorial terang", "created": "YYYY-MM-DD" }
  ],
  "default_style": "01-editorial-terang"
}
```

## Menambah gaya baru

Kalau user minta gaya lain padahal sudah punya:

1. Jangan hapus atau timpa gaya lama.
2. Buat folder baru dengan nomor urut berikutnya.
3. Tanya apakah gaya baru ini jadi bawaan, atau lama tetap bawaan.
4. Kalau gaya baru untuk keperluan tertentu, catat di `notes.md`, misalnya
   "dipakai untuk konten promo, bukan edukasi".

## Masalah yang sering muncul

**Semua cover terasa mirip.**
Arketipenya kurang jauh jaraknya. Ambil yang benar benar berlawanan: kertas
terang lawan hitam pekat, tipografi raksasa lawan kartu rapat.

**User bilang "bagus semua".**
Minta urutkan tiga teratas. Simpan tiga duanya, jangan memaksa satu.

**Teks meluber di cover tertentu.**
Jangan mengecilkan font sampai tidak terbaca. Potong teksnya. Judul cover yang
bagus jarang lebih dari delapan kata.
