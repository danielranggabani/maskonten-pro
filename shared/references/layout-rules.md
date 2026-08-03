# Aturan tata letak

Batasan teknis untuk semua carousel MasKonten. Dipakai saat menyusun HTML dan
saat memeriksa hasil.

---

## Kanvas

- Ukuran: 1080x1350 piksel, perbandingan 4 banding 5
- Ini ukuran paling aman untuk Instagram. Ukuran kotak 1080x1080 memakan ruang
  di feed lebih sedikit, jadi jangan dipakai kecuali user minta.
- Semua slide harus berukuran sama persis. Beda satu piksel akan terlihat
  seperti bergetar saat digeser.

## Margin

- Margin aman: 76 piksel di semua sisi
- Tidak ada teks penting yang boleh lebih dekat dari itu ke tepi
- Logo di sudut boleh sampai 54 piksel dari tepi

## Ukuran huruf minimum

| Peran | Minimum | Nyaman |
|---|---|---|
| Judul sampul | 68 | 90 sampai 110 |
| Judul slide | 52 | 62 sampai 76 |
| Teks isi | 28 | 32 sampai 40 |
| Keterangan | 17 | 20 sampai 25 |

Di bawah 28 piksel, teks tidak terbaca di layar ponsel. Kalau teks tidak muat,
**potong teksnya**, jangan mengecilkan hurufnya.

## Panjang baris

- Idealnya 30 sampai 45 karakter per baris
- Lebih dari 60 karakter jadi susah dibaca
- Atur dengan membatasi lebar blok, bukan dengan enter manual

## Kontras

- Teks utama terhadap latar: minimal 4,5 banding 1
- Teks besar di atas 40 piksel: minimal 3 banding 1
- Teks di atas foto **wajib** punya lapisan gelap atau terang di belakangnya.
  Foto yang terlihat gelap di satu bagian bisa terang di bagian lain.

## Logo

- Lebar 180 sampai 240 piksel untuk lencana di sudut
- Selalu punya varian putih dan gelap, pilih sesuai latar
- Jangan menaruh logo di atas wajah orang atau di atas teks

## Foto

- Resolusi sumber minimal 1400 piksel di sisi terpanjang
- Selalu pakai `object-fit: cover`, dan atur `object-position` supaya bagian
  penting tidak terpotong
- Wajah tidak boleh terpotong di bagian atas kepala
- Keterangan sumber ditaruh di dalam kotak foto, dengan lapisan gelap tipis

## Pemeriksaan wajib sebelum ekspor

Jalankan `shared/scripts/check-layout.mjs` untuk tiap slide. Yang harus nol:

1. Elemen keluar kanvas
2. Teks bertabrakan dengan teks lain
3. Teks tertutup logo atau lencana

Tabrakan yang **boleh** dan memang disengaja:

- keterangan sumber di atas foto
- lapisan gelap di atas foto
- elemen di dalam gambar SVG diagram
- lencana yang sengaja menumpang di tepi kartu

Kalau pemeriksa menandai hal di atas, itu wajar. Yang tidak boleh diabaikan
adalah teks menimpa teks.

## Kesalahan yang paling sering terjadi

**Teks meluber ke bawah kanvas.**
Penyebab: paragraf terlalu panjang. Penanganan: potong kalimat, bukan
mengecilkan huruf.

**Ruang kosong menganga di bawah.**
Penyebab: isi terlalu sedikit untuk tata letak yang dipilih. Penanganan: naikkan
blok teks dan besarkan judul, atau tambah satu butir isi yang bermakna.

**Dua kartu saling menimpa.**
Penyebab: tinggi kartu pertama dihitung terlalu pendek karena teksnya membungkus
lebih dari perkiraan. Penanganan: turunkan kartu kedua, atau pendekkan teks
kartu pertama.

**Judul menutupi wajah di foto sampul.**
Penanganan: geser blok teks ke bawah, atau ubah `object-position` fotonya.

**Slide terakhir kosong melompong.**
Penanganan: susunan tengah dengan ajakan, logo, dan satu kalimat. Jangan
dibiarkan cuma logo.
