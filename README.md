# MasKonten Pro

Bikin carousel edukasi yang konsisten sama brand kamu, lengkap dengan foto,
caption, rencana konten sebulan, dan analisis hasil posting.

Kamu jelasin brand kamu **sekali**. Setelah itu tiap carousel keluar dengan
warna, font, logo, dan gaya bahasa yang sama, tiap minggu, tanpa kamu mengulang
penjelasan.

---

## Isinya

| Perintah | Gunanya |
|---|---|
| `/maskonten-setup` | wawancara brand, siapkan folder kerja |
| `/maskonten-brand` | palet warna, font, varian logo, aturan bahasa |
| `/maskonten-style` | bikin beberapa gaya, pilih, simpan jadi template |
| `/maskonten-make` | ubah satu topik jadi carousel PNG siap posting |
| `/maskonten-image` | cari foto berlisensi jelas, atau bikin gambar dengan model |
| `/maskonten-edit` | komposit gambar, hapus latar, koreksi warna, tekstur |
| `/maskonten-plan` | rencana konten sebulan beserta pilar dan judulnya |
| `/maskonten-calendar` | kalender HTML, ekspor ke ICS, CSV, dan PDF |
| `/maskonten-caption` | caption, tiga pilihan hook, dan tagar |
| `/maskonten-kpi` | analisis hasil posting, lalu perbarui rencananya |
| `/maskonten-report` | laporan HTML untuk klien, ekspor ke PDF dan CSV |
| `/maskonten-recap` | rangkum keadaan folder, bungkus jadi zip |
| `/maskonten-doctor` | periksa yang belum siap, kasih perintah perbaikannya |

## Dua belas jenis konten

Bukan cuma edukasi. Tiap jenis punya susunan slide sendiri: edukasi, bantah
mitos, promo, peluncuran, cerita brand, testimoni, perbandingan, tutorial,
data, listicle, tanya jawab, dan di balik layar.

## Editing gambar

Bukan cuma filter. Ada alur komposit delapan langkah untuk menggabung beberapa
gambar jadi satu adegan yang menyatu, misalnya wajah tokoh dengan latar yang
berbeda.

Yang membedakan dari alat lain: sebelum ditempel, subjek **disamakan dulu**
terang, kontras, saturasi, dan suhu warnanya dengan latar. Ini yang bikin
hasilnya tidak terlihat seperti stiker.

Alat satuannya: hapus latar, koreksi warna lengkap dengan lift gamma gain,
tekstur grain, halftone, scanline, vignette, mode campur, dan preset resep.

## Yang bikin beda

**Konsisten, bukan sekadar bagus.** Gaya visual disimpan jadi template. Konten
minggu depan tetap kelihatan satu keluarga dengan konten minggu ini, walau
kamu ganti model AI ke yang lebih murah.

**Lisensi gambar dicatat otomatis.** Tiap konten yang memakai foto dapat berkas
`SOURCES.md` berisi sumber dan lisensinya. Kalau ada foto berlisensi menular
seperti CC BY-SA, kamu diberi tahu, bukan didiamkan. Ini penting buat akun
bisnis.

**Ada gerbang mutu.** Sebelum diekspor, tiap slide diperiksa: ada teks keluar
kanvas, ada teks bertabrakan. Yang gagal tidak diserahkan.

**Angka dibaca jujur.** Analisis KPI menolak menyimpulkan sebab akibat dari
data yang terlalu sedikit. Kamu tidak akan disuruh mengubah strategi gara gara
tiga postingan.

**Beberapa gaya sekaligus.** Boleh punya gaya untuk konten edukasi dan gaya
lain untuk promo. Yang lama tidak ditimpa.

**Bisa dilanjutkan besok.** `/maskonten-recap` merangkum keadaan folder jadi
satu berkas, jadi percakapan yang kepanjangan tinggal ditutup, dan percakapan
baru langsung tahu keadaan terakhir.

## Pasang lewat AI, tinggal salin

Buka Claude Code di folder tempat kamu simpan berkas zip, lalu tempel ini:

```text
Pasang skill MasKonten Pro dari berkas zip di folder ini.

Langkahnya:
1. Cari berkas maskonten-pro-*.zip di folder ini
2. Ekstrak ke folder maskonten-pro
3. Masuk ke foldernya, jalankan: bash install.sh
4. Sebutkan perintah apa saja yang sekarang tersedia

Kalau install.sh gagal, pasang manual:
- salin tiap folder di dalam skills/ ke ~/.claude/skills/
- salin folder shared/ ke ~/.claude/skills/maskonten-shared/
- di tiap SKILL.md yang barusan disalin, ganti semua tulisan
  ${CLAUDE_PLUGIN_ROOT}/shared jadi jalur folder maskonten-shared tadi

Terakhir, periksa Node, Playwright, dan Pillow sudah ada atau belum.
Kalau belum, kasih tau saya perintah pasangnya.
```

Setelah selesai, buka ulang Claude Code, lalu ketik `/maskonten-setup`.

## Pasang manual

**Cara paling gampang.** Unzip, lalu jalankan pemasangnya:

```bash
unzip maskonten-pro-0.2.0.zip -d maskonten-pro
cd maskonten-pro
bash install.sh
```

Buka ulang Claude Code. Ketik garis miring, semua perintah MasKonten sudah
muncul.

Kalau cuma mau dipasang untuk satu proyek:

```bash
bash install.sh --project
```

Mau dicopot:

```bash
bash install.sh --uninstall
```

**Windows.** Pakai Git Bash atau WSL untuk menjalankan perintah di atas. Kalau
tidak ada, salin manual tiap folder di dalam `skills/` ke
`C:\Users\<nama>\.claude\skills\`, lalu salin folder `shared/` ke
`C:\Users\<nama>\.claude\skills\maskonten-shared\`, dan ganti semua tulisan
`${CLAUDE_PLUGIN_ROOT}/shared` di dalam berkas `SKILL.md` dengan jalur folder
itu.

Kebutuhan:

```bash
npm install playwright
npx playwright install chromium
pip install pillow
```

Opsional, untuk gambar:

```bash
export UNSPLASH_ACCESS_KEY="..."     # gratis di unsplash.com/developers
export PEXELS_API_KEY="..."          # gratis di pexels.com/api
export OPENROUTER_API_KEY="..."      # kalau mau generate gambar
```

Wikimedia Commons tidak butuh kunci.

Jalankan `/maskonten-doctor` untuk memastikan semuanya terbaca.

## Alur sekali jalan

```
/maskonten-setup      jawab pertanyaannya, sekitar 5 menit
/maskonten-style      pilih tampilan dari 10 contoh
/maskonten-plan       rencana sebulan
/maskonten-make       kerjakan satu per satu dari rencana
/maskonten-caption    caption dan tagar
/maskonten-kpi        seminggu kemudian, kirim hasilnya
```

## Soal gambar

Urutan sumbernya sengaja dipatok: **Unsplash dulu**, lalu Wikimedia Commons,
lalu Pexels. Baru setelah ketiganya kosong, ditawarkan bikin gambar dengan
model.

Alasannya bukan cuma gratis. Foto asli lebih dipercaya pembaca, dan lisensinya
hitam putih.

Gambar dari mesin pencari, media berita, dan media sosial **tidak dipakai**.
Mencantumkan sumber bukan berarti dapat izin.

**Generate gambar lewat OpenRouter hanya jalan di Hermes.** Di Claude Code
jalur ini tidak tersedia, dan skill akan bilang apa adanya lalu menawarkan
jalur foto stok.

## Hasilnya

```
brand/          identitas brand, sekali isi
style/          gaya yang sudah kamu pilih
plan/           rencana konten
content/2026-08-05-judul/
├── slides.html
├── output/01.png ... 08.png    1080x1350, siap unggah
├── caption.md
└── SOURCES.md                  lisensi tiap gambar
report/         analisis hasil posting
```

## Batasan yang jujur

- Tidak mengunggah ke Instagram. Kamu yang unggah sendiri.
- Tidak menjamin viral. Yang bisa dijamin cuma konsisten dan cepat.
- Butuh internet untuk font dan pencarian gambar.
- Analisis KPI butuh data dari kamu. Skill ini tidak bisa membaca akunmu sendiri.

## Pembaruan

Beli sekali, file jadi milikmu. Pembaruan dikirim ke pembeli. Kalau kamu tidak
memperbarui, versi yang kamu punya tetap jalan.

## Lisensi

Lihat `LICENSE.txt`. Ringkasnya: satu pembelian untuk satu orang atau satu
perusahaan, boleh dipakai untuk konten klien, tidak boleh dijual ulang atau
disebarkan ulang.
