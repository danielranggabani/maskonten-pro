---
name: maskonten-kpi
description: Menganalisis hasil posting user, menemukan pola konten yang menang, lalu memperbarui rencana konten dan mengusulkan target berikutnya. Pakai saat user bilang "ini hasil postinganku", "analisa performa", "laporan mingguan", "kenapa engagement turun", "konten mana yang bagus", atau mengirim data insight.
metadata:
  tier: pro
  version: 0.1.0
---

# MasKonten KPI

Mengubah angka mentah dari platform jadi keputusan konten berikutnya.

## Langkah 1: terima data

User boleh mengirim dalam bentuk apa pun:

- tempel angka langsung di chat
- file CSV hasil ekspor
- tangkapan layar halaman insight

Yang dibutuhkan minimal, per konten: tanggal, judul atau topik, jangkauan,
suka, komentar, simpan, dan bagikan. Kalau ada: kunjungan profil, pengikut baru,
dan rasio penonton bukan pengikut.

Kalau ada kolom yang hilang, kerjakan dengan yang ada. Sebutkan kolom mana yang
hilang dan analisis apa yang jadi tidak bisa dilakukan.

Simpan data mentah ke `report/YYYY-Www-data.csv`.

## Langkah 2: hitung

Rumusnya ada di `${CLAUDE_PLUGIN_ROOT}/shared/references/kpi-formulas.md`. Yang wajib dihitung:

- **Tingkat interaksi** = (suka + komentar + simpan + bagikan) / jangkauan
- **Rasio simpan** = simpan / jangkauan — penanda paling kuat untuk konten
  edukasi, karena menandakan orang merasa ini berguna nanti
- **Rasio bagikan** = bagikan / jangkauan — penanda konten yang menyebar
- **Rasio bukan pengikut** = jangkauan bukan pengikut / total jangkauan

Bandingkan tiap konten terhadap **rata rata akun itu sendiri**, bukan terhadap
angka industri. Tolok ukur dari internet hampir selalu menyesatkan karena beda
ukuran akun dan beda bidang.

## Langkah 3: cari pola

Kelompokkan konten berdasarkan: pilar, format, panjang carousel, jenis sampul,
dan jenis hook. Lalu lihat mana yang di atas rata rata.

**Batas kejujuran yang wajib dipatuhi:**

- Di bawah 10 konten: tulis "indikasi awal", jangan menyimpulkan sebab akibat.
- Di bawah 5 konten per kelompok: sebutkan kelompok itu belum bisa dibandingkan.
- Kalau satu konten meledak jauh di atas lainnya, keluarkan dari rata rata dan
  bahas terpisah. Satu konten viral bisa merusak seluruh kesimpulan.
- Jangan bilang "karena", bilang "yang menonjol", kecuali polanya berulang di
  banyak konten.

Ini bukan basa basi. Kesimpulan yang dipaksakan dari data sedikit akan membuat
user mengubah strategi ke arah yang salah.

## Langkah 4: tulis analisis

Simpan ke `report/YYYY-Www-analisis.md`:

1. **Ringkasan angka** — rata rata minggu ini dibanding minggu sebelumnya
2. **Tiga yang menang** — apa isinya, dan apa persamaannya
3. **Tiga yang tertinggal** — apa yang kurang, tanpa menyalahkan
4. **Tiga perubahan konkret** — bisa langsung dikerjakan minggu depan
5. **Target minggu depan** — angka, dihitung dari garis dasar sendiri

Target ditulis begini: "naikkan rasio simpan dari 2,1% jadi 2,5% dalam empat
minggu". Jangan menjanjikan lipat ganda tanpa dasar.

## Langkah 5: perbarui rencana

Ubah `plan/` yang belum dieksekusi:

- perbesar porsi pilar yang menang
- kecilkan pilar yang tertinggal, jangan langsung dihapus, kasih satu
  kesempatan lagi dengan sudut berbeda
- salin pola sampul yang berhasil ke judul lain

Catat di file rencana bahwa perubahan ini berasal dari laporan tanggal berapa.

## Langkah 6: usulkan pengukuran

Kalau user belum punya target, usulkan tiga saja. Lebih dari itu tidak akan
dipantau. Untuk konten edukasi, urutan yang biasanya paling berguna:

1. Rasio simpan, penanda kegunaan
2. Rasio bukan pengikut, penanda pertumbuhan
3. Kunjungan profil, penanda niat

Jangkauan sengaja tidak di atas. Jangkauan gampang naik turun karena algoritma
dan bikin orang mengejar hal yang salah.

## Masalah yang sering muncul

**Datanya cuma tiga konten.**
Tetap kerjakan, tapi tulis jelas ini belum bisa jadi dasar keputusan.
Sarankan kumpulkan dulu sampai sekitar sepuluh.

**Semua angkanya turun.**
Cek dulu jumlah posting dan jedanya. Turun karena jarang posting itu beda
masalah dengan turun karena isinya kurang bagus.

**User minta jaminan viral.**
Jawab jujur: tidak ada yang bisa menjamin. Yang bisa dikendalikan cuma mutu,
frekuensi, dan konsistensi. Sampaikan sekali, jangan diulang ulang.
