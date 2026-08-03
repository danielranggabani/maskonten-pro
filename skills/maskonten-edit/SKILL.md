---
name: maskonten-edit
description: Menggabungkan beberapa gambar jadi satu adegan yang menyatu, sekaligus menyediakan alat hapus latar, koreksi warna, tekstur, dan mode campur. Pakai saat user minta "gabungin gambar", "hapus background", "tempel orangnya ke latar lain", "warnanya samain dong", "kasih tekstur", "color grading", "bikin komposit", atau menyebut subjek dan latar yang berbeda untuk satu slide.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten Edit

Dua kegunaan: **komposit** beberapa gambar jadi satu adegan, dan **alat satuan**
untuk memperbaiki satu gambar.

Semua lewat `${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py`.

## Kapan komposit dipakai

Saat user minta sesuatu yang tidak ada fotonya di dunia nyata. Contoh:
"slide 1 wajah Nikola Tesla dengan latar menara Tesla". Tidak ada satu foto pun
yang isinya begitu. Yang ada: foto potret Tesla, dan foto menaranya, terpisah.

## Alur komposit, delapan langkah

Jangan melompat. Langkah 4 dan 5 yang menentukan hasilnya terlihat menyatu atau
terlihat tempelan.

### 1. Tulis rencana adegan

Sebelum mengunduh apa pun, tulis dulu:

- siapa atau apa subjeknya
- latarnya apa
- subjek ditaruh di mana, kiri, tengah, atau kanan
- ukurannya berapa bagian dari lebar kanvas
- arah cahaya di latar, dari kiri atau kanan
- suasana warna yang dituju

Tunjukkan rencana ini ke user kalau adegannya rumit. Lebih murah salah di
tahap ini daripada setelah lima gambar diunduh.

### 2. Cari dua bahan, terpisah

Ikuti aturan sumber di `${CLAUDE_PLUGIN_ROOT}/shared/references/image-sources.md`.

Untuk **tokoh sejarah**, Wikimedia Commons duluan, bukan Unsplash. Di situ yang
ada, dan biasanya domain publik.
Untuk **benda, tempat, suasana**, Unsplash duluan.

Simpan mentahnya di `content/<slug>/raw/`.

### 3. Potong subjek

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py cutout raw/subjek.jpg --out raw/subjek-cut.png \
  --mode auto --feather 1.0 --despill 0.4 --crop
```

`--mode auto` memakai rembg kalau ada, kalau tidak turun ke jalur ambang warna.

**Minta izin dulu sebelum memasang rembg.** Modelnya sekitar 176 MB dan diunduh
sekali. Kalimatnya kira kira:

> Untuk hasil potong yang bersih saya perlu rembg. Sekali pasang butuh unduhan
> model sekitar 176 MB. Mau dipasang, atau pakai cara sederhana dulu yang
> hasilnya lebih kasar?

Kalau user menolak, tetap kerjakan dengan `--mode ambang`, lalu **katakan apa
adanya** bahwa tepinya kasar dan cuma cocok untuk latar polos.

`--despill` membuang warna latar lama yang nyangkut di rambut. Wajib dipakai
kalau latar aslinya berwarna kuat, misalnya hijau atau biru.

### 4. Baca kedua gambar

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py analyze raw/subjek-cut.png
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py analyze raw/latar.jpg
```

Perhatikan bedanya. Subjek terang 154 ditempel ke latar terang 30 akan terlihat
seperti stiker. Itu masalah yang diselesaikan langkah berikutnya.

### 5. Samakan subjek ke latar

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py match raw/subjek-cut.png \
  --ref raw/latar.jpg --out raw/subjek-cocok.png --kekuatan 0.85
```

Ini menggeser terang, kontras, saturasi, dan suhu subjek mengikuti latar.

`--kekuatan` 0 sampai 1. Nilai 0,85 biasanya pas. Turunkan ke 0,6 kalau
subjeknya jadi terlalu larut dan wajahnya hilang.

**Jangan lewati langkah ini.** Ini satu satunya yang membedakan komposit yang
meyakinkan dengan tempelan.

### 6. Tempel

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py compose raw/latar.jpg raw/subjek-cocok.png \
  --out assets/adegan.jpg \
  --scale 0.58 --pos 0.34,1.0 \
  --shadow 0.35 --shadow-x 12 --shadow-y 16 --shadow-blur 20 \
  --blur-bg 2
```

- `--scale` bagian dari lebar latar. 0,5 sampai 0,7 biasanya wajar untuk orang.
- `--pos` titik x dan y dalam pecahan. `y=1.0` berarti kaki subjek menyentuh
  tepi bawah.
- `--shadow` bayangan kontak. Tanpa ini subjek terlihat melayang. Arahnya
  disesuaikan dengan arah cahaya di latar.
- `--blur-bg` blur tipis di latar. Memberi kesan kedalaman, seperti lensa asli.

### 7. Satukan

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py texture assets/adegan.jpg \
  --out assets/adegan.jpg --grain 10 --vignette 26
```

Grain yang sama di seluruh gambar menyatukan dua sumber yang berbeda tingkat
kehalusannya. Ini trik lama yang selalu bekerja.

### 8. Periksa

Jalankan `analyze` sekali lagi pada hasil akhir dan bandingkan dengan latar
aslinya. Lalu lihat gambarnya sendiri dan periksa:

- tepi rambut, masih ada garis putih tersisa atau tidak
- bayangan, arahnya sama dengan bayangan lain di latar atau tidak
- ukuran, subjeknya masuk akal atau terlalu besar
- resolusi, subjek jangan sampai lebih buram daripada latar

## Alat satuan

Bisa dipakai sendiri, tanpa komposit.

### Koreksi warna

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py grade foto.jpg --out foto.jpg \
  --exposure 1.05 --contrast 1.12 --saturation 0.9 \
  --temp -8 --tint 0 --lift 0.02 --gamma 1.05 --gain 1.0
```

- `--temp` positif menghangatkan, negatif mendinginkan
- `--tint` positif ke hijau, negatif ke ungu
- `--lift` mengangkat bayangan, bikin kesan film
- `--gamma` mengubah nada tengah
- `--gain` mengubah sorotan

### Tekstur

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py texture foto.jpg --out foto.jpg \
  --grain 12 --vignette 30 --scanline 0
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py texture foto.jpg --out cetak.jpg --halftone
```

### Mode campur

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py blend bawah.jpg atas.jpg --out hasil.jpg \
  --mode soft-light --opacity 0.5
```

Mode tersedia: multiply, screen, overlay, soft-light, add, subtract,
difference, darker, lighter.

Pemakaian yang sering berguna: tumpuk tekstur kertas dengan `multiply`, tumpuk
cahaya atau gradasi dengan `screen`, satukan warna dengan `soft-light`.

### Preset

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/edit.py preset foto.jpg \
  ${CLAUDE_PLUGIN_ROOT}/shared/presets/majalah.json --out foto.jpg
```

Preset adalah resep bernama. Gunanya supaya semua slide dalam satu carousel
diolah dengan angka yang sama persis. Daftar preset bawaan ada di
`${CLAUDE_PLUGIN_ROOT}/shared/presets/`. Boleh bikin baru, salin salah satunya lalu ubah angkanya.

## Lisensi gambar gabungan

Komposit memakai dua sampai empat gambar, dan lisensinya bisa berbeda beda.

**Aturannya: yang paling ketat menang.** Kalau subjeknya CC BY-SA dan latarnya
Unsplash, hasil gabungannya ikut terikat CC BY-SA.

Catat semua lapisan di `content/<slug>/SOURCES.md`:

```markdown
| Lapisan | Berkas | Sumber | Lisensi |
|---|---|---|---|
| subjek | subjek.jpg | Commons: Nama Berkas | CC BY-SA 4.0 |
| latar | latar.jpg | Unsplash photo-xxxx | Unsplash License |

Lisensi gabungan: CC BY-SA 4.0, karena lapisan subjek menular.
```

Beri tahu user kalau ada yang menular. Jangan didiamkan.

## Batas yang harus dijaga

- **Jangan menempelkan orang nyata ke adegan yang tidak pernah terjadi** lalu
  menyajikannya seolah foto asli. Untuk tokoh sejarah dengan latar simbolik,
  itu ilustrasi dan wajar, tapi tetap tandai di `SOURCES.md` sebagai gambar
  gabungan.
- **Jangan membuat komposit yang bisa dibaca sebagai bukti peristiwa.**
- **Jangan menempelkan wajah orang ke badan orang lain.**

## Masalah yang sering muncul

**Tepi subjek masih ada garis putih.**
Naikkan `--feather` ke 1,5 dan pakai `--despill 0.5`. Kalau masih, potongannya
memang kurang bersih, pakai rembg.

**Subjek terlihat melayang.**
Belum ada bayangan kontak. Tambah `--shadow 0.3` sampai 0,45.

**Subjek terlalu tajam dibanding latar.**
Latar difoto dengan bukaan lebar. Tambah `--blur-bg 2` sampai 4, atau turunkan
ketajaman subjek lewat `grade --sharpen 0.85`.

**Warna subjek jadi aneh setelah match.**
Turunkan `--kekuatan` ke 0,5 sampai 0,6. Kalau beda latarnya ekstrem, cari
subjek lain yang pencahayaannya lebih mirip. Itu lebih cepat daripada memaksa.

**Jalur ambang menghapus baju putih subjek.**
Memang begitu cara kerjanya, dia membuang warna yang mirip latar. Kalau
subjeknya berwarna mirip latar, jalur ini tidak bisa dipakai. Harus rembg.
