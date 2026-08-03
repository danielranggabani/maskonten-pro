# Model gambar lewat OpenRouter

**Hanya jalan di Hermes.** Di Claude Code jalur ini tidak tersedia. Kalau user
memintanya di Claude Code, katakan apa adanya, lalu tawarkan jalur stok di
`image-sources.md`.

---

## Sebelum memanggil

1. Coba stok gratis dulu. Sungguh. Foto asli hampir selalu lebih dipercaya
   pembaca, dan gratis.
2. Kunci dibaca dari variabel lingkungan `OPENROUTER_API_KEY`. Jangan menulis
   kunci ke berkas mana pun di folder kerja, dan jangan menampilkannya.
3. Sebutkan perkiraan biaya ke user, lalu minta konfirmasi. Jangan generate
   diam diam.

## Cari model yang masih hidup

Daftar model di OpenRouter berubah terus. **Jangan menghafal nama model.**
Tanyakan langsung sebelum dipakai:

```bash
curl -s https://openrouter.ai/api/v1/models \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  | python3 -c "
import json,sys
d=json.load(sys.stdin)
for m in d.get('data',[]):
    mo=m.get('architecture',{}).get('output_modalities',[])
    if 'image' in mo:
        p=m.get('pricing',{})
        print(f\"{m['id']:55} {p.get('image','?')}\")
"
```

Ambil dari hasil itu, bukan dari ingatan. Kalau daftarnya kosong, berarti akun
user belum punya akses model gambar.

## Memanggil

```bash
curl -s https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "<id-model-dari-daftar>",
    "messages": [{"role":"user","content":"<prompt>"}],
    "modalities": ["image","text"]
  }'
```

Bentuk balasan berbeda beda tergantung model. Yang umum: gambar dikembalikan
sebagai data URL base64 di dalam pesan. Simpan ke berkas, jangan biarkan
menumpuk di riwayat percakapan.

## Menulis prompt gambar

Yang menghasilkan gambar berguna untuk carousel:

- **Sebut gayanya, bukan cuma isinya.** "ilustrasi garis tipis, satu warna,
  latar polos" lebih terkendali daripada "gambar bagus tentang badminton".
- **Minta latar polos** kalau gambar itu akan ditumpangi teks.
- **Sebut warnanya** dari `brand/tokens.json`, supaya nyambung dengan slide.
- **Minta ruang kosong** di sisi tertentu kalau teks akan diletakkan di situ.
- Bikin gambar dengan perbandingan yang sama dengan slot di slide, jangan
  memaksa memotong nanti.

Contoh yang terarah:

```
Ilustrasi datar sebuah kok bulu tangkis, garis tipis, satu warna ungu #a830eb
di atas latar hitam pekat, tanpa bayangan, tanpa teks, ruang kosong di sisi
kanan, perbandingan 3 banding 2.
```

## Yang tidak boleh dibuat

- Gambar yang meniru orang nyata.
- Gambar yang terlihat seperti foto peristiwa nyata. Untuk konten edukasi ini
  menyesatkan, dan kalau ketahuan merusak kepercayaan akun user.
- Logo atau merek milik orang lain.

Aman: latar abstrak, tekstur, ilustrasi, ikon, diagram.

## Wajib dicatat

Tandai di `SOURCES.md` bahwa gambar itu dibuat model, sebutkan model dan
tanggalnya. User berhak tahu mana yang foto asli dan mana yang bukan.

```markdown
| img-03.jpg | dibuat dengan model <id-model> | 2026-08-03 | bukan foto asli |
```

## Kalau gagal

| Gejala | Sebab biasanya | Tindakan |
|---|---|---|
| 401 | kunci salah atau kosong | periksa `OPENROUTER_API_KEY` |
| 402 | saldo habis | beri tahu user, tawarkan jalur stok |
| 404 model | id model sudah mati | ambil daftar model lagi |
| hasil kosong | model itu bukan model gambar | periksa `output_modalities` |
| gambar tidak nyambung | prompt terlalu abstrak | sebut benda, gaya, dan warna |
