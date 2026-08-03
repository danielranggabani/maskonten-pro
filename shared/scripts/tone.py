#!/usr/bin/env python3
"""
Samakan gaya foto dari sumber yang beda beda.

Foto Unsplash, Wikimedia, dan Pexels warnanya pasti berantakan kalau
digabung. Skrip ini menyamakannya supaya satu carousel terlihat satu keluarga.

Pakai:
    python3 tone.py --in raw/ --out assets/ --mode duotone \\
        --dark "#0e031a" --light "#f0c8ff"

    python3 tone.py --in raw/ --out assets/ --mode grayscale
    python3 tone.py --in raw/ --out assets/ --mode tint --light "#a830eb"

Pilihan lain:
    --ratio 3:2        perbandingan hasil potong, bawaan 3:2
    --width 1400       lebar hasil, bawaan 1400
    --focus 0.5        titik fokus vertikal saat memotong, 0 atas 1 bawah
    --contrast 1.15    penguat kontras sebelum diwarnai
"""
import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageEnhance, ImageOps
except ImportError:
    sys.exit("Pillow belum terpasang. jalankan: pip install pillow")

EKSTENSI = {".jpg", ".jpeg", ".png", ".webp"}


def hex_ke_rgb(s):
    s = s.strip().lstrip("#")
    if len(s) != 6:
        raise argparse.ArgumentTypeError(f"kode warna harus 6 digit hex, dapat: {s}")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def duotone(img, dark, light):
    """Petakan tingkat terang piksel ke garis warna dark sampai light."""
    abu = ImageOps.grayscale(img)
    lut = []
    for kanal in range(3):
        lut += [round(dark[kanal] + (light[kanal] - dark[kanal]) * (i / 255))
                for i in range(256)]
    return Image.merge("RGB", [abu, abu, abu]).point(lut)


def tint(img, warna, kekuatan=0.35):
    """Pertahankan warna asli, geser sedikit ke arah warna brand."""
    lapis = Image.new("RGB", img.size, warna)
    return Image.blend(img.convert("RGB"), lapis, kekuatan)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--in", dest="masuk", required=True)
    p.add_argument("--out", dest="keluar", required=True)
    p.add_argument("--mode", choices=["duotone", "grayscale", "tint"], default="duotone")
    p.add_argument("--dark", type=hex_ke_rgb, default="#101014")
    p.add_argument("--light", type=hex_ke_rgb, default="#f2f0f6")
    p.add_argument("--ratio", default="3:2")
    p.add_argument("--width", type=int, default=1400)
    p.add_argument("--focus", type=float, default=0.5)
    p.add_argument("--contrast", type=float, default=1.15)
    a = p.parse_args()

    masuk, keluar = Path(a.masuk), Path(a.keluar)
    if not masuk.is_dir():
        sys.exit(f"folder sumber tidak ada: {masuk}")
    keluar.mkdir(parents=True, exist_ok=True)

    rw, rh = (int(x) for x in a.ratio.split(":"))
    target = (a.width, round(a.width * rh / rw))

    berkas = sorted(f for f in masuk.iterdir() if f.suffix.lower() in EKSTENSI)
    if not berkas:
        sys.exit(f"tidak ada gambar di {masuk}")

    for f in berkas:
        img = Image.open(f).convert("RGB")
        asli = img.size
        img = ImageOps.fit(img, target, method=Image.LANCZOS,
                           centering=(0.5, a.focus))
        img = ImageEnhance.Contrast(img).enhance(a.contrast)

        if a.mode == "duotone":
            hasil = duotone(img, a.dark, a.light)
        elif a.mode == "grayscale":
            hasil = ImageOps.grayscale(img).convert("RGB")
        else:
            hasil = tint(img, a.light)

        tujuan = keluar / (f.stem + ".jpg")
        hasil.save(tujuan, "JPEG", quality=90, optimize=True)

        peringatan = ""
        if min(asli) < 900:
            peringatan = "  <- sumber kecil, bisa pecah kalau dipajang besar"
        print(f"{tujuan.name}  {target[0]}x{target[1]}  dari {f.name} "
              f"({asli[0]}x{asli[1]}){peringatan}")


if __name__ == "__main__":
    main()
