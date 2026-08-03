---
name: maskonten-recap
description: Memindai folder kerja MasKonten, menulis ringkasan keadaan terakhir ke STATUS.md, lalu membungkusnya jadi zip untuk disimpan atau dipindahkan. Pakai saat user bilang "recap", "chat udah kepanjangan", "lanjut di chat baru", "rangkum progres", "bikin zip", "backup kerjaan", atau saat percakapan baru dimulai di folder yang sudah ada isinya.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Recap

Menutup satu percakapan dengan rapi, dan membuka percakapan berikutnya tanpa
kehilangan konteks.

Percakapan yang kepanjangan bikin model melambat dan mulai lupa keputusan awal.
Daripada memaksa terus, tutup saja, lalu buka baru dan jalankan ini.

## Kapan dipakai

- Percakapan sudah panjang dan mulai terasa berat
- Mau pindah ke perangkat lain
- Mau menyimpan cadangan sebelum perubahan besar
- Percakapan **baru** di folder yang sudah ada isinya, supaya tahu keadaannya

## Langkah 1: pindai

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/recap.py --dir .
```

Skrip itu membaca semuanya lalu menulis `STATUS.md` berisi:

- bahasa yang dipakai
- brand sudah lengkap atau masih ada isian TODO
- daftar gaya tersimpan, mana yang jadi bawaan
- daftar rencana
- daftar konten beserta jumlah slide, ada caption atau tidak, ada sumber atau
  tidak
- daftar laporan
- saran langkah berikutnya

`STATUS.md` dibuat otomatis. Jangan diedit tangan, jalankan ulang saja.

## Langkah 2: baca dan lengkapi

Skrip cuma melihat berkas. Yang tidak bisa dia lihat: keputusan yang diambil di
percakapan, dan kenapa diambilnya.

Setelah menjalankan skrip, **tambahkan bagian catatan di bawah `STATUS.md`**
berisi hal yang tidak terekam di berkas mana pun:

```markdown
## Catatan dari percakapan

- Gaya 02 dibuat khusus untuk konten promo, jangan dipakai untuk edukasi
- User menolak memakai foto tokoh nyata untuk materi berbayar
- Warna aksen sempat diganti dari biru ke ungu tanggal 3 Agustus
- Rencana Agustus belum disetujui, masih menunggu data dari klien
```

Bagian ini yang paling berguna buat percakapan berikutnya. Tulis singkat, poin
saja, maksimal sepuluh baris.

## Langkah 3: bungkus

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/recap.py --dir . --zip
```

Bawaannya **tanpa gambar PNG**, supaya zip-nya kecil dan enak dikirim. Kalau
mau lengkap dengan semua hasil render:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/shared/scripts/recap.py --dir . --zip --isi konten
```

Yang selalu dibuang dari zip: `node_modules`, `__pycache__`, `.git`, `dist`.

Berkas zip diberi nama dengan tanggal dan jam, jadi tidak akan menimpa yang
lama.

## Langkah 4: tutup

Sebutkan ke user:

- berkas apa yang dihasilkan dan besarnya
- ringkasan tiga baris keadaan terakhir
- kalimat yang bisa dipakai untuk membuka percakapan berikutnya

Contoh kalimat pembuka yang disarankan:

> Lanjutkan pekerjaan MasKonten di folder ini. Baca `STATUS.md` dulu.

## Kalau dipakai di percakapan baru

Urutannya dibalik: jalankan skrip dulu, baca `STATUS.md`, baru kerjakan
permintaan user. Jangan membaca seluruh isi folder satu per satu, itu boros dan
lambat.

Kalau `STATUS.md` sudah ada tapi tanggalnya lama, jalankan ulang skripnya.
Jangan percaya ringkasan yang usang.

## Masalah yang sering muncul

**STATUS.md bilang brand siap padahal isinya masih TODO.**
Skrip menghitung jumlah TODO dan menyebutkannya. Baca angkanya, jangan cuma
baca kata "siap".

**Zip-nya besar sekali.**
Jalankan tanpa `--isi konten`. Gambar hasil render bisa dibuat ulang dari HTML
kapan saja, jadi tidak wajib ikut.

**Folder kerjanya di tempat lain.**
Pakai `--dir` dengan jalur ke folder itu.
