#!/usr/bin/env python3
"""
Ambil warna dominan dari logo, lalu usulkan palet empat peran.

Pakai:
    python3 palette.py brand/logo/logo.png
    python3 palette.py brand/logo/logo.png --json

Hasilnya cuma usulan. Yang memutuskan tetap user.
"""
import argparse
import colorsys
import json
import sys
from collections import Counter
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow belum terpasang. jalankan: pip install pillow")


def rgb_ke_hex(c):
    return "#{:02x}{:02x}{:02x}".format(*c)


def terang(c):
    """Tingkat terang relatif, dipakai untuk menghitung kontras."""
    def kanal(v):
        v = v / 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (kanal(x) for x in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def kontras(a, b):
    la, lb = terang(a), terang(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("logo")
    p.add_argument("--json", action="store_true")
    p.add_argument("--top", type=int, default=6)
    a = p.parse_args()

    jalur = Path(a.logo)
    if not jalur.exists():
        sys.exit(f"berkas tidak ada: {jalur}")

    img = Image.open(jalur).convert("RGBA")
    img.thumbnail((240, 240))

    hitung = Counter()
    for x in range(img.width):
        for y in range(img.height):
            r, g, b, al = img.getpixel((x, y))
            if al < 200:
                continue
            # bulatkan supaya gradasi halus tidak dihitung sebagai warna berbeda
            hitung[(r // 24 * 24, g // 24 * 24, b // 24 * 24)] += 1

    if not hitung:
        sys.exit("tidak ada piksel padat. logo mungkin transparan seluruhnya.")

    urut = hitung.most_common(a.top * 3)

    # buang warna yang nyaris putih atau nyaris hitam, itu biasanya latar
    kandidat = []
    for warna, n in urut:
        h, l, s = colorsys.rgb_to_hls(*[v / 255 for v in warna])
        if l > 0.94 or l < 0.06:
            continue
        kandidat.append((warna, n, s, l))

    if not kandidat:
        kandidat = [(w, n, 0, 0.5) for w, n in urut[: a.top]]

    aksen = max(kandidat, key=lambda k: k[2] * 0.7 + k[1] / urut[0][1] * 0.3)[0]

    palet = {
        "bg": "#ffffff",
        "ink": "#101014",
        "accent": rgb_ke_hex(aksen),
        "muted": "#6f6f78",
    }

    k_teks = kontras((16, 16, 20), (255, 255, 255))
    k_aksen = kontras(aksen, (255, 255, 255))

    if a.json:
        print(json.dumps({"palette": palet,
                          "contrast": {"ink_on_bg": round(k_teks, 2),
                                       "accent_on_bg": round(k_aksen, 2)}},
                         indent=2))
        return

    print(f"warna dominan di {jalur.name}:\n")
    for warna, n, s, l in kandidat[: a.top]:
        print(f"  {rgb_ke_hex(warna)}   {n} piksel")

    print("\nusulan palet:")
    for peran, nilai in palet.items():
        print(f"  {peran:8} {nilai}")

    print(f"\nkontras teks di atas latar : {k_teks:.2f} banding 1")
    print(f"kontras aksen di atas latar: {k_aksen:.2f} banding 1")
    if k_aksen < 4.5:
        print("\ncatatan: aksennya kurang kontras untuk teks kecil.")
        print("pakai aksen itu sebagai bidang atau garis saja, teks pakai warna tinta.")


if __name__ == "__main__":
    main()
