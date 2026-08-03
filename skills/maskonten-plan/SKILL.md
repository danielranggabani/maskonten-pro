---
name: maskonten-plan
description: Menyusun rencana konten carousel berisi pilar, judul, format, dan tanggal, berdasarkan data brand dan hasil laporan sebelumnya. Pakai saat user bilang "bikin rencana konten", "content plan", "jadwal posting", "mau posting apa bulan ini", "kalender konten", atau "bingung mau bahas apa".
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Plan

Menghasilkan rencana konten yang bisa langsung dieksekusi, bukan daftar ide
mengambang.

## Langkah 1: baca konteks

- `brand/brand.md` untuk bidang, audiens, tujuan
- `brand/voice.md` untuk batasan bahasa
- `.maskonten/state.json` untuk gaya yang tersedia
- `report/` kalau ada, ambil analisis terbaru
- `plan/` kalau ada, jangan mengulang judul yang sudah pernah dibuat

Kalau ada hasil laporan, rencana wajib condong ke format dan topik yang
terbukti jalan. Sebutkan alasannya di file rencana, supaya user tahu ini bukan
tebakan.

## Langkah 2: tanya cakupan

Tiga pertanyaan sekaligus:

1. Rencana untuk berapa lama? Default satu bulan. Paket Lite maksimal 7 hari.
2. Berapa konten per minggu? Ambil dari `brand/brand.md` kalau sudah ada.
3. Ada momen khusus? Peluncuran, promo, hari besar, jadwal libur.

## Langkah 3: tetapkan pilar

Baca `${CLAUDE_PLUGIN_ROOT}/shared/references/content-types.md` dulu. Rencana yang bagus mencampur
beberapa jenis konten, bukan dua belas kali edukasi. Porsi yang sehat ada di
bagian akhir berkas itu.

Tiga sampai lima pilar. Lebih dari itu, akun jadi tidak punya wajah.

Kerangka yang biasanya cocok untuk konten edukasi:

- **Ilmu dasar** — hal yang dikira orang sudah tahu padahal belum
- **Salah kaprah** — bantah mitos, format paling gampang dibagikan
- **Cara kerja** — langkah, urutan, panduan praktis
- **Bukti dan angka** — data, studi kasus, hasil nyata
- **Cerita** — tokoh, sejarah, perjalanan

Untuk tiap pilar tulis: tujuannya apa, dan bagaimana tahu pilar itu berhasil.

## Langkah 4: susun kalender

Untuk tiap konten, tulis lengkap:

| Kolom | Isi |
|---|---|
| Tanggal | tanggal posting |
| Pilar | salah satu pilar di atas |
| Judul kerja | kalimat sampul, bukan sekadar topik |
| Jenis | salah satu dari dua belas jenis di content-types.md |
| Sudut | kenapa orang berhenti scroll |
| Slide | perkiraan jumlah, 6 sampai 12 |
| Tujuan | simpan, bagikan, komentar, atau kunjungan profil |
| Bahan | data atau foto yang perlu disiapkan user |

Judul kerja harus sudah berupa kalimat jadi. "Mitos raket mahal" itu topik,
bukan judul. "Raket 3 juta gak bikin smash kamu lebih keras" itu judul.

Sebar pilarnya, jangan menumpuk satu pilar berturut turut.

## Langkah 5: simpan

Tulis ke `plan/YYYY-MM.md`. Formatnya ada di
`${CLAUDE_PLUGIN_ROOT}/shared/templates/plan-template.md`.

Tambahkan bagian **Bahan yang perlu disiapkan user** di paling bawah, berisi
daftar data, foto, atau izin yang harus dikumpulkan sendiri. Ini yang paling
sering bikin rencana mandek.

## Langkah 6: tutup

Sebutkan:

- berapa konten yang direncanakan
- pilar apa saja dan porsinya
- konten mana yang paling siap dikerjakan duluan
- perintah berikutnya: `/maskonten-make` dengan judul dari rencana

## Masalah yang sering muncul

**Rencananya jadi daftar topik biasa.**
Judulnya belum berupa kalimat. Perbaiki dulu sebelum diserahkan.

**Semua konten mengajak beli.**
Batasi. Untuk akun edukasi, satu dari lima sudah cukup, sisanya beri manfaat
dulu. Kalau tidak, jangkauannya turun sendiri.

**User minta rencana setahun.**
Boleh untuk pilar dan tema besar, tapi kalender detail cukup satu bulan.
Konten yang direncanakan terlalu jauh biasanya tidak jadi dipakai.
