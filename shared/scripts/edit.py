#!/usr/bin/env python3
"""
Alat edit gambar MasKonten.

Delapan subperintah:
    analyze   baca terang, kontras, suhu, dan saturasi sebuah gambar
    cutout    hapus latar, lembutkan tepi, buang pantulan warna latar lama
    match     samakan subjek dengan latar, ini kunci komposit yang meyakinkan
    compose   tempel subjek ke latar, lengkap dengan bayangan kontak
    grade     koreksi warna manual
    texture   grain, vignette, halftone, scanline, kertas
    blend     tumpuk dua gambar dengan mode campur
    preset    jalankan resep bernama dari berkas JSON

Contoh alur komposit lengkap:
    python3 edit.py cutout subjek.jpg --out subjek.png
    python3 edit.py match subjek.png --ref latar.jpg --out subjek-cocok.png
    python3 edit.py compose latar.jpg subjek-cocok.png --out hasil.jpg \\
        --scale 0.62 --pos 0.34,1.0 --shadow 0.35
    python3 edit.py texture hasil.jpg --out hasil.jpg --grain 10 --vignette 26

Butuh Pillow. rembg opsional, cuma untuk cutout mode ai.
"""
import argparse
import json
import math
import sys
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageStat
except ImportError:
    sys.exit("Pillow belum terpasang. jalankan: pip install pillow")


# ----------------------------------------------------------------- pembantu

def buka(p, rgba=False):
    f = Path(p)
    if not f.exists():
        sys.exit(f"berkas tidak ada: {f}")
    return Image.open(f).convert("RGBA" if rgba else "RGB")


def simpan(img, keluar):
    k = Path(keluar)
    k.parent.mkdir(parents=True, exist_ok=True)
    if k.suffix.lower() in (".jpg", ".jpeg"):
        img.convert("RGB").save(k, "JPEG", quality=92, optimize=True)
    else:
        img.save(k, optimize=True)
    print(f"tersimpan: {k}  {img.size[0]}x{img.size[1]}")


def statistik(img, mask=None):
    """Angka dasar sebuah gambar. Dipakai analyze dan match."""
    rgb = img.convert("RGB")
    st = ImageStat.Stat(rgb, mask)
    r, g, b = st.mean
    terang = 0.2126 * r + 0.7152 * g + 0.0722 * b
    kontras = sum(ImageStat.Stat(rgb.convert("L"), mask).stddev) or 0.0
    # suhu kasar: selisih merah dan biru. positif berarti hangat
    suhu = r - b
    # saturasi kasar: rata jarak tiap kanal ke rata rata abu
    hsv = ImageStat.Stat(rgb.convert("HSV"), mask).mean
    return {
        "terang": round(terang, 2),
        "kontras": round(kontras, 2),
        "suhu": round(suhu, 2),
        "saturasi": round(hsv[1], 2),
        "rgb": [round(x, 1) for x in (r, g, b)],
    }


def lut_kanal(fungsi):
    return [max(0, min(255, int(fungsi(i)))) for i in range(256)]


# ----------------------------------------------------------------- analyze

def cmd_analyze(a):
    img = buka(a.gambar)
    s = statistik(img)
    if a.json:
        print(json.dumps(s, indent=2))
        return
    print(f"{Path(a.gambar).name}  {img.size[0]}x{img.size[1]}")
    print(f"  terang   : {s['terang']}   (0 gelap, 255 terang)")
    print(f"  kontras  : {s['kontras']}   (di bawah 35 berarti datar)")
    print(f"  suhu     : {s['suhu']}   (positif hangat, negatif dingin)")
    print(f"  saturasi : {s['saturasi']}")
    if min(img.size) < 900:
        print("\ncatatan: resolusi kecil, bisa pecah kalau dipajang besar.")


# ----------------------------------------------------------------- cutout

def cutout_rembg(img):
    from rembg import remove, new_session
    return remove(img, session=new_session("u2net")).convert("RGBA")


def cutout_ambang(img, toleransi=38):
    """Cadangan tanpa rembg. Buang warna yang mirip warna sudut.

    Cuma jalan untuk latar polos. Hasilnya kasar, dan itu memang disebutkan.
    """
    rgba = img.convert("RGBA")
    w, h = rgba.size
    sudut = [rgba.getpixel(p) for p in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
    latar = tuple(sum(c[i] for c in sudut) // 4 for i in range(3))

    px = rgba.load()
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            jarak = math.sqrt((r - latar[0]) ** 2 + (g - latar[1]) ** 2 + (b - latar[2]) ** 2)
            if jarak < toleransi:
                px[x, y] = (r, g, b, 0)
    return rgba


def buang_pantulan(img, kekuatan=0.6):
    """Kurangi warna latar lama yang nyangkut di tepi rambut."""
    r, g, b, al = img.split()
    tepi = al.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(2))
    abu = img.convert("L").convert("RGB")
    campur = Image.blend(img.convert("RGB"), abu, kekuatan)
    hasil = Image.composite(campur, img.convert("RGB"), tepi.point(lambda v: min(255, v * 2)))
    keluar = hasil.convert("RGBA")
    keluar.putalpha(al)
    return keluar


def cmd_cutout(a):
    img = buka(a.gambar)
    mode = a.mode

    if mode == "auto":
        try:
            import rembg  # noqa: F401
            mode = "ai"
        except ImportError:
            mode = "ambang"
            print("rembg belum terpasang, pakai jalur ambang warna.")
            print("hasilnya kasar dan cuma cocok untuk latar polos.")
            print("kalau mau hasil bersih: pip install \"rembg[cpu]\"")

    if mode == "ai":
        try:
            keluar = cutout_rembg(img)
        except ImportError:
            sys.exit("rembg belum terpasang. jalankan: pip install \"rembg[cpu]\"")
        except Exception as e:
            sys.exit(f"rembg gagal: {e}")
    else:
        keluar = cutout_ambang(img, a.toleransi)

    if a.feather > 0:
        al = keluar.getchannel("A").filter(ImageFilter.GaussianBlur(a.feather))
        keluar.putalpha(al)

    if a.despill > 0:
        keluar = buang_pantulan(keluar, a.despill)

    if a.crop:
        kotak = keluar.getchannel("A").getbbox()
        if kotak:
            keluar = keluar.crop(kotak)

    al = keluar.getchannel("A")
    total = al.size[0] * al.size[1]
    kosong = sum(1 for v in al.getdata() if v < 10)
    print(f"transparan: {kosong / total * 100:.1f} persen")
    if kosong / total < 0.05:
        print("peringatan: hampir tidak ada yang terhapus. latar mungkin tidak polos.")
    simpan(keluar, a.out)


# ----------------------------------------------------------------- match

def cmd_match(a):
    subjek = buka(a.gambar, rgba=True)
    latar = buka(a.ref)

    mask = subjek.getchannel("A")
    s_sub = statistik(subjek, mask)
    s_lat = statistik(latar)

    rgb = subjek.convert("RGB")

    # 1. terang
    if s_sub["terang"] > 1:
        faktor = (s_lat["terang"] / s_sub["terang"]) ** a.kekuatan
        faktor = max(0.55, min(1.8, faktor))
        rgb = ImageEnhance.Brightness(rgb).enhance(faktor)

    # 2. kontras
    if s_sub["kontras"] > 1:
        f_k = (s_lat["kontras"] / s_sub["kontras"]) ** (a.kekuatan * 0.7)
        f_k = max(0.7, min(1.4, f_k))
        rgb = ImageEnhance.Contrast(rgb).enhance(f_k)

    # 3. saturasi
    if s_sub["saturasi"] > 1:
        f_s = (s_lat["saturasi"] / s_sub["saturasi"]) ** (a.kekuatan * 0.8)
        f_s = max(0.5, min(1.6, f_s))
        rgb = ImageEnhance.Color(rgb).enhance(f_s)

    # 4. suhu, geser merah dan biru berlawanan arah
    beda = (s_lat["suhu"] - s_sub["suhu"]) * a.kekuatan
    if abs(beda) > 1:
        g = round(beda / 2)
        r_c, g_c, b_c = rgb.split()
        r_c = r_c.point(lut_kanal(lambda i: i + g))
        b_c = b_c.point(lut_kanal(lambda i: i - g))
        rgb = Image.merge("RGB", (r_c, g_c, b_c))

    keluar = rgb.convert("RGBA")
    keluar.putalpha(mask)

    print("subjek sebelum :", s_sub)
    print("latar          :", s_lat)
    print("subjek sesudah :", statistik(keluar, mask))
    simpan(keluar, a.out)


# ----------------------------------------------------------------- compose

def cmd_compose(a):
    latar = buka(a.latar)
    subjek = buka(a.subjek, rgba=True)

    lebar = round(latar.width * a.scale)
    tinggi = round(subjek.height * lebar / subjek.width)
    subjek = subjek.resize((lebar, tinggi), Image.LANCZOS)

    px, py = (float(v) for v in a.pos.split(","))
    x = round(latar.width * px - lebar / 2)
    y = round(latar.height * py - tinggi)

    hasil = latar.convert("RGBA")

    if a.blur_bg > 0:
        hasil = hasil.filter(ImageFilter.GaussianBlur(a.blur_bg)).convert("RGBA")

    if a.shadow > 0:
        bayang = Image.new("RGBA", hasil.size, (0, 0, 0, 0))
        siluet = Image.new("RGBA", subjek.size, (0, 0, 0, 255))
        siluet.putalpha(subjek.getchannel("A"))
        bayang.paste(siluet, (x + a.shadow_x, y + a.shadow_y), siluet)
        bayang = bayang.filter(ImageFilter.GaussianBlur(a.shadow_blur))
        al = bayang.getchannel("A").point(lambda v: int(v * a.shadow))
        bayang.putalpha(al)
        hasil = Image.alpha_composite(hasil, bayang)

    lapis = Image.new("RGBA", hasil.size, (0, 0, 0, 0))
    lapis.paste(subjek, (x, y), subjek)
    hasil = Image.alpha_composite(hasil, lapis)

    print(f"subjek {lebar}x{tinggi} di titik {x},{y}")
    simpan(hasil, a.out)


# ----------------------------------------------------------------- grade

def cmd_grade(a):
    img = buka(a.gambar, rgba=True)
    al = img.getchannel("A")
    rgb = img.convert("RGB")

    if a.exposure != 1.0:
        rgb = ImageEnhance.Brightness(rgb).enhance(a.exposure)
    if a.contrast != 1.0:
        rgb = ImageEnhance.Contrast(rgb).enhance(a.contrast)
    if a.saturation != 1.0:
        rgb = ImageEnhance.Color(rgb).enhance(a.saturation)
    if a.sharpen != 1.0:
        rgb = ImageEnhance.Sharpness(rgb).enhance(a.sharpen)

    if a.temp != 0:
        r, g, b = rgb.split()
        r = r.point(lut_kanal(lambda i: i + a.temp))
        b = b.point(lut_kanal(lambda i: i - a.temp))
        rgb = Image.merge("RGB", (r, g, b))

    if a.tint != 0:
        r, g, b = rgb.split()
        g = g.point(lut_kanal(lambda i: i + a.tint))
        rgb = Image.merge("RGB", (r, g, b))

    # lift gamma gain: bayangan, tengah, sorotan
    if (a.lift, a.gamma, a.gain) != (0, 1.0, 1.0):
        def kurva(i):
            v = i / 255
            v = v + a.lift * (1 - v)
            v = max(0.0, v) ** (1 / max(0.05, a.gamma))
            v = v * a.gain
            return v * 255
        lut = lut_kanal(kurva) * 3
        rgb = rgb.point(lut)

    keluar = rgb.convert("RGBA")
    keluar.putalpha(al)
    simpan(keluar, a.out)


# ----------------------------------------------------------------- texture

def tambah_grain(img, kekuatan, seed=7):
    import random
    rnd = random.Random(seed)
    w, h = img.size
    bising = Image.new("L", (w, h))
    bising.putdata([128 + rnd.randint(-kekuatan, kekuatan) for _ in range(w * h)])
    bising = bising.filter(ImageFilter.GaussianBlur(0.3)).convert("RGB")
    return ImageChops.overlay(img.convert("RGB"), bising)


def tambah_vignette(img, kekuatan):
    w, h = img.size
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    cx, cy = w / 2, h / 2
    maks = math.sqrt(cx ** 2 + cy ** 2)
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            d = math.sqrt((x - cx) ** 2 + (y - cy) ** 2) / maks
            v = int(255 * min(1, max(0, (d - 0.45) / 0.55)) * (kekuatan / 100))
            px[x, y] = v
            if x + 1 < w:
                px[x + 1, y] = v
            if y + 1 < h:
                px[x, y + 1] = v
                if x + 1 < w:
                    px[x + 1, y + 1] = v
    mask = mask.filter(ImageFilter.GaussianBlur(max(w, h) / 40))
    gelap = Image.new("RGB", (w, h), (0, 0, 0))
    return Image.composite(gelap, img.convert("RGB"), mask)


def tambah_scanline(img, kekuatan, jarak=3):
    rgb = img.convert("RGB")
    lapis = Image.new("L", rgb.size, 255)
    px = lapis.load()
    for y in range(0, rgb.size[1], jarak):
        for x in range(rgb.size[0]):
            px[x, y] = 255 - kekuatan
    return ImageChops.multiply(rgb, lapis.convert("RGB"))


def tambah_halftone(img, ukuran=4):
    abu = img.convert("L")
    kecil = abu.resize((abu.width // ukuran, abu.height // ukuran), Image.LANCZOS)
    titik = kecil.convert("1", dither=Image.FLOYDSTEINBERG)
    return titik.resize(abu.size, Image.NEAREST).convert("RGB")


def cmd_texture(a):
    img = buka(a.gambar)
    if a.grain > 0:
        img = tambah_grain(img, a.grain)
    if a.scanline > 0:
        img = tambah_scanline(img, a.scanline)
    if a.halftone:
        img = tambah_halftone(img, a.halftone_size)
    if a.vignette > 0:
        img = tambah_vignette(img, a.vignette)
    simpan(img, a.out)


# ----------------------------------------------------------------- blend

def soft_light(bawah, atas):
    def f(a_, b_):
        a_, b_ = a_ / 255, b_ / 255
        v = (1 - 2 * b_) * a_ * a_ + 2 * b_ * a_ if b_ < 0.5 else \
            2 * a_ * (1 - b_) + math.sqrt(a_) * (2 * b_ - 1)
        return int(max(0, min(1, v)) * 255)
    return Image.eval(ImageChops.multiply(bawah, atas), lambda v: v) if False else \
        Image.merge("RGB", [
            Image.frombytes("L", bawah.size,
                            bytes(f(p, q) for p, q in zip(bawah.getchannel(i).tobytes(),
                                                          atas.getchannel(i).tobytes())))
            for i in range(3)
        ])


def cmd_blend(a):
    bawah = buka(a.bawah)
    atas = buka(a.atas).resize(bawah.size, Image.LANCZOS)

    mode = {
        "multiply": ImageChops.multiply,
        "screen": ImageChops.screen,
        "overlay": ImageChops.overlay,
        "add": ImageChops.add,
        "subtract": ImageChops.subtract,
        "difference": ImageChops.difference,
        "darker": ImageChops.darker,
        "lighter": ImageChops.lighter,
    }

    hasil = soft_light(bawah, atas) if a.mode == "soft-light" else mode[a.mode](bawah, atas)

    if a.opacity < 1.0:
        hasil = Image.blend(bawah, hasil, a.opacity)
    simpan(hasil, a.out)


# ----------------------------------------------------------------- preset

def cmd_preset(a):
    f = Path(a.berkas)
    if not f.exists():
        sys.exit(f"preset tidak ada: {f}")
    resep = json.loads(f.read_text(encoding="utf-8"))
    print(f"preset: {resep.get('nama', f.stem)}")

    img = buka(a.gambar)
    g = resep.get("grade", {})
    if g:
        if g.get("exposure", 1) != 1:
            img = ImageEnhance.Brightness(img).enhance(g["exposure"])
        if g.get("contrast", 1) != 1:
            img = ImageEnhance.Contrast(img).enhance(g["contrast"])
        if g.get("saturation", 1) != 1:
            img = ImageEnhance.Color(img).enhance(g["saturation"])
        if g.get("temp", 0):
            r, gc, b = img.split()
            r = r.point(lut_kanal(lambda i: i + g["temp"]))
            b = b.point(lut_kanal(lambda i: i - g["temp"]))
            img = Image.merge("RGB", (r, gc, b))

    t = resep.get("texture", {})
    if t.get("grain"):
        img = tambah_grain(img, t["grain"])
    if t.get("scanline"):
        img = tambah_scanline(img, t["scanline"])
    if t.get("halftone"):
        img = tambah_halftone(img, t.get("halftone_size", 4))
    if t.get("vignette"):
        img = tambah_vignette(img, t["vignette"])

    simpan(img, a.out)


# ----------------------------------------------------------------- cli

def main():
    p = argparse.ArgumentParser(description="alat edit gambar MasKonten")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("analyze", help="baca angka dasar gambar")
    s.add_argument("gambar")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fungsi=cmd_analyze)

    s = sub.add_parser("cutout", help="hapus latar")
    s.add_argument("gambar")
    s.add_argument("--out", required=True)
    s.add_argument("--mode", choices=["auto", "ai", "ambang"], default="auto")
    s.add_argument("--toleransi", type=int, default=38)
    s.add_argument("--feather", type=float, default=0.8)
    s.add_argument("--despill", type=float, default=0.0)
    s.add_argument("--crop", action="store_true")
    s.set_defaults(fungsi=cmd_cutout)

    s = sub.add_parser("match", help="samakan subjek dengan latar")
    s.add_argument("gambar")
    s.add_argument("--ref", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--kekuatan", type=float, default=0.85)
    s.set_defaults(fungsi=cmd_match)

    s = sub.add_parser("compose", help="tempel subjek ke latar")
    s.add_argument("latar")
    s.add_argument("subjek")
    s.add_argument("--out", required=True)
    s.add_argument("--scale", type=float, default=0.6)
    s.add_argument("--pos", default="0.5,1.0", help="x,y dalam pecahan, y=1 berarti kaki di bawah")
    s.add_argument("--shadow", type=float, default=0.0)
    s.add_argument("--shadow-x", type=int, default=10)
    s.add_argument("--shadow-y", type=int, default=14)
    s.add_argument("--shadow-blur", type=float, default=18)
    s.add_argument("--blur-bg", type=float, default=0.0)
    s.set_defaults(fungsi=cmd_compose)

    s = sub.add_parser("grade", help="koreksi warna")
    s.add_argument("gambar")
    s.add_argument("--out", required=True)
    s.add_argument("--exposure", type=float, default=1.0)
    s.add_argument("--contrast", type=float, default=1.0)
    s.add_argument("--saturation", type=float, default=1.0)
    s.add_argument("--sharpen", type=float, default=1.0)
    s.add_argument("--temp", type=int, default=0, help="positif hangat, negatif dingin")
    s.add_argument("--tint", type=int, default=0, help="positif hijau, negatif ungu")
    s.add_argument("--lift", type=float, default=0.0)
    s.add_argument("--gamma", type=float, default=1.0)
    s.add_argument("--gain", type=float, default=1.0)
    s.set_defaults(fungsi=cmd_grade)

    s = sub.add_parser("texture", help="grain, vignette, halftone, scanline")
    s.add_argument("gambar")
    s.add_argument("--out", required=True)
    s.add_argument("--grain", type=int, default=0)
    s.add_argument("--vignette", type=int, default=0)
    s.add_argument("--scanline", type=int, default=0)
    s.add_argument("--halftone", action="store_true")
    s.add_argument("--halftone-size", type=int, default=4)
    s.set_defaults(fungsi=cmd_texture)

    s = sub.add_parser("blend", help="tumpuk dua gambar")
    s.add_argument("bawah")
    s.add_argument("atas")
    s.add_argument("--out", required=True)
    s.add_argument("--mode", default="overlay",
                   choices=["multiply", "screen", "overlay", "soft-light", "add",
                            "subtract", "difference", "darker", "lighter"])
    s.add_argument("--opacity", type=float, default=1.0)
    s.set_defaults(fungsi=cmd_blend)

    s = sub.add_parser("preset", help="jalankan resep dari berkas JSON")
    s.add_argument("gambar")
    s.add_argument("berkas")
    s.add_argument("--out", required=True)
    s.set_defaults(fungsi=cmd_preset)

    a = p.parse_args()
    a.fungsi(a)


if __name__ == "__main__":
    main()
