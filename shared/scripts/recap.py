#!/usr/bin/env python3
"""
Pindai folder kerja MasKonten, tulis ringkasan, lalu bungkus jadi zip.

Gunanya: percakapan yang sudah kepanjangan tinggal ditutup. Buka percakapan
baru, jalankan ini, dan model baru langsung tahu keadaan terakhir tanpa
membaca seluruh riwayat.

Pakai:
    python3 recap.py                    pindai folder sekarang
    python3 recap.py --dir maskonten
    python3 recap.py --zip              sekalian bungkus jadi zip
    python3 recap.py --zip --isi konten kalau mau ikutkan berkas PNG
"""
import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path


def ukuran(p: Path):
    n = p.stat().st_size
    return f"{n // 1024} KB" if n >= 1024 else f"{n} B"


def baca_json(p: Path, bawaan=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return bawaan if bawaan is not None else {}


def hitung_todo(p: Path):
    if not p.exists():
        return None
    return p.read_text(encoding="utf-8", errors="ignore").count("TODO")


def pindai(akar: Path):
    d = {"akar": str(akar.resolve()), "waktu": datetime.now().strftime("%Y-%m-%d %H:%M")}

    d["state"] = baca_json(akar / ".maskonten" / "state.json")
    d["config"] = baca_json(akar / ".maskonten" / "config.json")

    d["brand_ada"] = (akar / "brand" / "brand.md").exists()
    d["brand_todo"] = hitung_todo(akar / "brand" / "brand.md")
    d["tokens_ada"] = (akar / "brand" / "tokens.json").exists()
    d["logo"] = [p.name for p in (akar / "brand" / "logo").glob("*")
                 if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".svg", ".webp")] \
        if (akar / "brand" / "logo").is_dir() else []

    gaya = []
    if (akar / "style").is_dir():
        for f in sorted((akar / "style").iterdir()):
            if f.is_dir():
                gaya.append({
                    "id": f.name,
                    "template": (f / "template.html").exists(),
                    "panduan": (f / "STYLE.md").exists(),
                })
    d["gaya"] = gaya

    d["rencana"] = sorted(p.name for p in (akar / "plan").glob("*.md")) \
        if (akar / "plan").is_dir() else []

    konten = []
    if (akar / "content").is_dir():
        for f in sorted((akar / "content").iterdir()):
            if not f.is_dir():
                continue
            png = sorted((f / "output").glob("*.png")) if (f / "output").is_dir() else []
            konten.append({
                "slug": f.name,
                "slide": len(png),
                "html": (f / "slides.html").exists(),
                "caption": (f / "caption.md").exists(),
                "sumber": (f / "SOURCES.md").exists(),
            })
    d["konten"] = konten

    d["laporan"] = sorted(p.name for p in (akar / "report").glob("*")) \
        if (akar / "report").is_dir() else []

    return d


def tulis_status(d, akar: Path):
    b = []
    b.append("# Status MasKonten\n")
    b.append(f"Dipindai {d['waktu']} di `{d['akar']}`\n")
    b.append("Berkas ini dibuat otomatis. Jangan diedit tangan, jalankan ulang saja.\n")

    b.append("\n## Ringkas\n")
    st = d["state"]
    b.append(f"- Bahasa: {st.get('lang', 'belum diatur')}")
    b.append(f"- Brand: {'siap' if d['brand_ada'] else 'BELUM ADA'}"
             + (f", {d['brand_todo']} isian masih TODO" if d["brand_todo"] else ""))
    b.append(f"- Warna dan font: {'siap' if d['tokens_ada'] else 'BELUM ADA'}")
    b.append(f"- Logo: {', '.join(d['logo']) if d['logo'] else 'belum ada'}")
    b.append(f"- Gaya tersimpan: {len(d['gaya'])}"
             + (f", bawaan {st.get('default_style')}" if st.get("default_style") else ""))
    b.append(f"- Rencana: {len(d['rencana'])} berkas")
    b.append(f"- Konten dibuat: {len(d['konten'])}")
    b.append(f"- Laporan: {len(d['laporan'])} berkas")

    if d["gaya"]:
        b.append("\n## Gaya\n")
        b.append("| id | template | panduan |")
        b.append("|---|---|---|")
        for g in d["gaya"]:
            b.append(f"| {g['id']} | {'ya' if g['template'] else 'TIDAK'} "
                     f"| {'ya' if g['panduan'] else 'TIDAK'} |")

    if d["konten"]:
        b.append("\n## Konten\n")
        b.append("| slug | slide | caption | sumber |")
        b.append("|---|---|---|---|")
        for k in d["konten"]:
            b.append(f"| {k['slug']} | {k['slide']} | "
                     f"{'ya' if k['caption'] else 'tidak'} | "
                     f"{'ya' if k['sumber'] else 'tidak'} |")

    b.append("\n## Langkah berikutnya\n")
    saran = []
    if not d["brand_ada"]:
        saran.append("jalankan `/maskonten-setup`")
    elif d["brand_todo"]:
        saran.append("lengkapi isian TODO lewat `/maskonten-brand`")
    if not d["gaya"]:
        saran.append("jalankan `/maskonten-style` untuk memilih tampilan")
    if not d["rencana"]:
        saran.append("jalankan `/maskonten-plan` untuk menyusun rencana")
    if d["gaya"] and d["rencana"] and not d["konten"]:
        saran.append("jalankan `/maskonten-make` untuk konten pertama")
    if len(d["konten"]) >= 5 and not d["laporan"]:
        saran.append("sudah cukup konten, jalankan `/maskonten-kpi` setelah ada data")
    if not saran:
        saran.append("semuanya siap, lanjutkan produksi lewat `/maskonten-make`")
    b += [f"- {s}" for s in saran]

    p = akar / "STATUS.md"
    p.write_text("\n".join(b) + "\n", encoding="utf-8")
    return p


def buat_zip(akar: Path, sertakan_konten: bool):
    tujuan = akar.parent / f"{akar.name}-{datetime.now().strftime('%Y%m%d-%H%M')}"
    sementara = akar.parent / f".{akar.name}-bungkus"
    if sementara.exists():
        shutil.rmtree(sementara)
    sementara.mkdir(parents=True)

    def abaikan(direktori, isi):
        buang = {"node_modules", "__pycache__", ".git", "dist"}
        hasil = [n for n in isi if n in buang or n.endswith(".pyc")]
        if not sertakan_konten and Path(direktori).name == "content":
            hasil += [n for n in isi if (Path(direktori) / n).is_dir()]
        return set(hasil)

    for f in akar.iterdir():
        if f.name.startswith(".") and f.name != ".maskonten":
            continue
        tujuan_f = sementara / f.name
        if f.is_dir():
            shutil.copytree(f, tujuan_f, ignore=abaikan)
        else:
            shutil.copy2(f, tujuan_f)

    arsip = shutil.make_archive(str(tujuan), "zip", root_dir=sementara)
    shutil.rmtree(sementara)
    return Path(arsip)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dir", default=".")
    p.add_argument("--zip", action="store_true")
    p.add_argument("--isi", choices=["ringkas", "konten"], default="ringkas",
                   help="ringkas berarti gambar PNG tidak ikut, biar zip-nya kecil")
    a = p.parse_args()

    akar = Path(a.dir)
    if not akar.is_dir():
        sys.exit(f"folder tidak ada: {akar}")

    d = pindai(akar)
    berkas = tulis_status(d, akar)
    print(f"tersimpan: {berkas}")
    print(f"  gaya {len(d['gaya'])}, konten {len(d['konten'])}, rencana {len(d['rencana'])}")

    if a.zip:
        arsip = buat_zip(akar, a.isi == "konten")
        print(f"tersimpan: {arsip}  {ukuran(arsip)}")
        if a.isi == "ringkas":
            print("  gambar PNG tidak diikutkan. pakai --isi konten kalau mau lengkap.")


if __name__ == "__main__":
    main()
