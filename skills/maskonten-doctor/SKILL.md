---
name: maskonten-doctor
description: Memeriksa kesiapan MasKonten, mulai dari file brand, gaya tersimpan, alat render, sampai kunci API, lalu memberi tahu apa yang perlu diperbaiki. Pakai saat user bilang "cek setup", "kenapa error", "maskonten gak jalan", "periksa konfigurasi", "render gagal", atau sebelum menjalankan pekerjaan besar pertama kali.
metadata:
  tier: lite
  version: 0.1.0
---

# MasKonten Doctor

Memeriksa apa yang siap dan apa yang belum, lalu memberi satu langkah perbaikan
untuk tiap masalah.

## Yang diperiksa

Jalankan berurutan, laporkan semuanya sekaligus di akhir. Jangan berhenti di
kegagalan pertama.

### 1. Berkas kerja

| Periksa | Kalau tidak ada |
|---|---|
| `brand/brand.md` | jalankan `/maskonten-setup` |
| `brand/tokens.json` | jalankan `/maskonten-brand` |
| `brand/voice.md` | jalankan `/maskonten-brand` |
| `brand/logo/` berisi file | logo opsional, sebut saja belum ada |
| `.maskonten/state.json` | jalankan `/maskonten-setup` |
| `style/` berisi minimal satu gaya | jalankan `/maskonten-style` |

Tandai juga isian yang masih `TODO` di `brand.md`.

### 2. Alat render

```bash
node --version
node -e "require('playwright'); console.log('playwright ok')"
python3 -c "import PIL; print('pillow ok')"
```

Kalau Playwright belum ada:

```bash
npm install playwright
npx playwright install chromium
```

Kalau Pillow belum ada:

```bash
pip install pillow
```

### 3. Font

Pastikan font yang disebut di `tokens.json` bisa diambil. Kalau render berjalan
tanpa jaringan, font web tidak akan termuat dan hasilnya berubah jadi font
bawaan sistem. Beri tahu user kalau ini terjadi, karena hasilnya akan berbeda
dari yang dia harapkan.

### 4. Kunci API, hanya untuk paket Pro

Periksa keberadaannya saja, **jangan pernah menampilkan isinya**:

```bash
[ -n "$UNSPLASH_ACCESS_KEY" ] && echo "unsplash ok" || echo "unsplash kosong"
[ -n "$PEXELS_API_KEY" ] && echo "pexels ok" || echo "pexels kosong"
[ -n "$OPENROUTER_API_KEY" ] && echo "openrouter ok" || echo "openrouter kosong"
```

Wikimedia Commons tidak butuh kunci.

Kalau ada kunci yang tertulis di dalam file di folder kerja, itu masalah
keamanan. Beri tahu user untuk memindahkannya ke variabel lingkungan dan
memastikan file itu masuk `.gitignore`.

### 5. Hasil render terakhir

Kalau ada `content/*/output/`, periksa ukuran gambarnya. Semua harus sesuai
kanvas di `config.json`, biasanya 1080x1350. Ukuran yang meleset berarti
render dijalankan dengan pengaturan berbeda.

## Bentuk laporan

Kelompokkan jadi tiga:

```
Siap
- brand.md lengkap
- 2 gaya tersimpan, bawaan: 01-editorial-terang

Perlu perhatian
- brand/logo/ kosong, lencana akan pakai teks
- OPENROUTER_API_KEY belum diisi, generate gambar tidak jalan

Harus diperbaiki
- playwright belum terpasang, render tidak bisa jalan
  perbaikan: npm install playwright && npx playwright install chromium
```

Tiap baris di kelompok terakhir wajib punya satu perintah perbaikan yang bisa
langsung disalin.

## Masalah yang sering muncul

**Render menghasilkan gambar kosong.**
Biasanya jalur file salah, atau HTML dibuka sebelum font selesai dimuat.
Tambahkan jeda tunggu di skrip render, dan pastikan jalurnya absolut.

**Warna hasil render beda dari yang di HTML.**
Ada lapisan tekstur atau mode campuran yang menumpuk. Periksa elemen dengan
`mix-blend-mode`.

**Gambar hasil terlihat pecah.**
Sumbernya beresolusi rendah, atau logo diperbesar melebihi ukuran aslinya.
