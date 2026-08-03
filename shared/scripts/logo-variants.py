#!/usr/bin/env python3
"""
Bikin varian logo supaya bisa dipakai di latar terang maupun gelap.

Hasil:
    logo-asli.png     dipotong ke kotak isi
    logo-putih.png    semua piksel jadi putih
    logo-tinta.png    semua piksel jadi warna tinta
    logo-aksen.png    semua piksel jadi warna aksen (kalau --accent diisi)

Pakai:
    python3 logo-variants.py brand/logo/logo.png
    python3 logo-variants.py brand/logo/logo.png --accent "#a830eb"
"""
import argparse
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow belum terpasang. jalankan: pip install pillow")


def hex_ke_rgb(s):
    s = s.strip().lstrip("#")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def warnai(img, rgb):
    """Ganti semua warna, alpha dipertahankan supaya bentuknya tetap."""
    hasil = img.copy()
    px = hasil.load()
    for x in range(hasil.width):
        for y in range(hasil.height):
            al = px[x, y][3]
            if al > 0:
                px[x, y] = (*rgb, al)
    return hasil


def main():
    p = argparse.ArgumentParser()
    p.add_argument("logo")
    p.add_argument("--accent", type=hex_ke_rgb, default=None)
    p.add_argument("--ink", type=hex_ke_rgb, default="#101014")
    a = p.parse_args()

    jalur = Path(a.logo)
    if not jalur.exists():
        sys.exit(f"berkas tidak ada: {jalur}")

    keluar = jalur.parent
    img = Image.open(jalur).convert("RGBA")
    asli = img.size

    kotak = img.getchannel("A").getbbox()
    if kotak is None:
        sys.exit("logo transparan seluruhnya, tidak ada yang bisa dipotong.")
    img = img.crop(kotak)

    img.save(keluar / "logo-asli.png", optimize=True)
    warnai(img, (255, 255, 255)).save(keluar / "logo-putih.png", optimize=True)
    warnai(img, a.ink).save(keluar / "logo-tinta.png", optimize=True)
    if a.accent:
        warnai(img, a.accent).save(keluar / "logo-aksen.png", optimize=True)

    print(f"sumber : {asli[0]}x{asli[1]}")
    print(f"dipotong ke isi: {img.width}x{img.height}")
    print(f"tersimpan di {keluar}/")

    if img.width < 600:
        print("\ncatatan: logo di bawah 600 piksel akan pecah kalau dipajang besar.")
        print("untuk lencana kecil di sudut, ukuran ini masih aman.")

    if img.mode == "RGBA" and img.getchannel("A").getextrema()[0] == 255:
        print("\ncatatan: logo tidak punya area transparan.")
        print("kalau latarnya putih, latar itu akan kelihatan di slide gelap.")


if __name__ == "__main__":
    main()
