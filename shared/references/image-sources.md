# Sumber gambar

Urutannya wajib: Unsplash dulu, lalu Wikimedia Commons, lalu Pexels. Jangan
lompat sebelum yang di atas benar benar tidak ada yang cocok.

---

## 1. Unsplash

Lisensi: Unsplash License. Gratis, boleh untuk keperluan komersial, tanpa minta
izin. Atribusi tidak wajib tapi tetap dicatat di `SOURCES.md`.

### Dengan kunci API

Kunci gratis dari `unsplash.com/developers`, taruh di variabel lingkungan
`UNSPLASH_ACCESS_KEY`.

```bash
curl -s -H "Authorization: Client-ID $UNSPLASH_ACCESS_KEY" \
  "https://api.unsplash.com/search/photos?query=badminton&per_page=20&orientation=landscape"
```

Ambil dari hasil: `id`, `urls.regular`, `user.name`, `links.html`.

### Tanpa kunci API

Halaman pencariannya bisa dibaca langsung untuk mengambil ID foto:

```
https://unsplash.com/s/photos/<kata-kunci>
```

Lalu unduh dengan pola ini, ganti `<ID>` dengan id fotonya:

```
https://images.unsplash.com/photo-<ID>?fm=jpg&q=75&w=1400&fit=max
```

Naikkan `w` kalau gambar akan dipajang besar. Untuk kanvas 1080, lebar 1400
sudah cukup.

### Kata kunci yang berhasil

Cari **benda dan tempat**, bukan konsep. "shuttlecock" ada hasilnya, "semangat
juang" tidak. Kalau hasilnya kurang, coba bahasa Inggris, isinya jauh lebih
banyak daripada bahasa Indonesia.

---

## 2. Wikimedia Commons

Dipakai untuk tokoh nyata, peristiwa, benda bersejarah, dan apa pun yang butuh
sumber terverifikasi.

Lisensinya campur campur, jadi **wajib dicek satu per satu lewat API**, bukan
dari klaim halaman.

### Cari berkas

```bash
curl -s -G "https://commons.wikimedia.org/w/api.php" \
  --data-urlencode "action=query" \
  --data-urlencode "format=json" \
  --data-urlencode "generator=search" \
  --data-urlencode "gsrsearch=bulu tangkis" \
  --data-urlencode "gsrnamespace=6" \
  --data-urlencode "gsrlimit=20" \
  --data-urlencode "prop=imageinfo" \
  --data-urlencode "iiprop=url|size|extmetadata" \
  --data-urlencode "iiurlwidth=1500"
```

### Yang dibaca dari hasil

- `extmetadata.LicenseShortName` — lisensinya
- `extmetadata.Artist` — nama pemotret, buang tag HTML-nya
- `imageinfo.thumburl` — tautan unduh ukuran sedang
- `width` dan `height` — tolak yang di bawah 1200 piksel

### Arti lisensinya

| Lisensi | Boleh dipakai | Wajib sebut sumber | Menular ke slide |
|---|---|---|---|
| CC0 | ya | tidak | tidak |
| Domain publik | ya | tidak | tidak |
| CC BY | ya | ya | tidak |
| CC BY-SA | ya | ya | **ya** |
| Non-commercial | **jangan** | | |
| Fair use | **jangan** | | |

CC BY-SA itu copyleft. Slide yang memuatnya ikut terikat lisensi yang sama.
Untuk konten sosial biasa ini tidak masalah, tapi user berhak tahu. Sebutkan.

### Kata kunci

Bahasa Indonesia berhasil untuk hal lokal: "bulu tangkis", "kejuaraan desa".
Bahasa Inggris untuk yang umum. Untuk tokoh, cari nama lengkapnya, lalu buka
kategori yang muncul.

### Yang sering jadi jebakan

- Hasil pindaian koran atau majalah sering berlisensi salah. Periksa dua kali.
- Gambar berwatermark agensi stok jangan dipakai walau ditandai bebas.
- Berkas beresolusi di bawah 800 piksel biasanya tidak layak pajang.

---

## 3. Pexels

Cadangan. Lisensi Pexels: gratis, boleh komersial, atribusi tidak wajib.

Kunci gratis dari `pexels.com/api`, taruh di `PEXELS_API_KEY`.

```bash
curl -s -H "Authorization: $PEXELS_API_KEY" \
  "https://api.pexels.com/v1/search?query=badminton&per_page=20&orientation=landscape"
```

---

## Yang tidak boleh, tanpa pengecualian

Jangan mengambil gambar dari:

- Google Images atau mesin pencari lain
- situs berita seperti CNN, Detik, Kompas
- Instagram, Facebook, X, Pinterest
- kantor berita seperti AFP, Reuters, Antara, kecuali membeli lisensinya

Mencantumkan sumber **bukan** izin. Atribusi hanya berlaku kalau lisensinya
memang mengizinkan pemakaian ulang. Kalau user memaksa, sampaikan risikonya
sekali dengan jelas, lalu tawarkan jalur yang sah: foto sendiri, stok gratis,
atau beli lisensi.

---

## Catat ke SOURCES.md

Tiap konten yang memakai gambar dari luar wajib punya berkas ini:

```markdown
# Sumber gambar

| Berkas | Sumber | Lisensi | Kredit |
|---|---|---|---|
| img-01.jpg | Unsplash photo-1722087642932 | Unsplash License | nama pemotret |
| img-02.jpg | Commons: Nama Berkas.jpg | CC BY-SA 4.0 | nama pemotret |

Catatan: slide yang memuat img-02 ikut terikat CC BY-SA 4.0.
```
