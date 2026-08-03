#!/usr/bin/env python3
"""
Ekspor MasKonten ke format yang bisa dibuka orang lain.

    csv     ambil tabel dari berkas markdown, jadikan CSV
    ics     ubah kalender konten jadi berkas kalender
    pdf     gabung PNG carousel jadi satu PDF

Untuk PDF laporan berformat rapi, pakai export-pdf.mjs, karena itu merender
HTML lewat peramban.

Contoh:
    python3 export.py csv plan/2026-08.md --out plan/2026-08.csv
    python3 export.py ics plan/2026-08.md --out plan/2026-08.ics
    python3 export.py pdf content/mitos-kok/output --out content/mitos-kok/deck.pdf
"""
import argparse
import csv
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path


# ----------------------------------------------------------------- csv

def tabel_markdown(teks):
    """Ambil semua tabel pipa dari markdown. Kembalikan daftar baris."""
    tabel, sekarang = [], []
    for baris in teks.splitlines():
        b = baris.strip()
        if b.startswith("|") and b.endswith("|"):
            sel = [s.strip() for s in b.strip("|").split("|")]
            # lewati baris pemisah ---|---
            if all(re.fullmatch(r":?-{2,}:?", s) for s in sel if s):
                continue
            sekarang.append(sel)
        elif sekarang:
            tabel.append(sekarang)
            sekarang = []
    if sekarang:
        tabel.append(sekarang)
    return tabel


def cmd_csv(a):
    f = Path(a.sumber)
    if not f.exists():
        sys.exit(f"berkas tidak ada: {f}")

    tabel = tabel_markdown(f.read_text(encoding="utf-8"))
    if not tabel:
        sys.exit("tidak ada tabel di berkas itu.")

    pilih = tabel[a.index] if a.index < len(tabel) else tabel[0]
    if a.index >= len(tabel):
        print(f"tabel ke-{a.index} tidak ada, pakai tabel pertama.")

    keluar = Path(a.out)
    keluar.parent.mkdir(parents=True, exist_ok=True)
    with keluar.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerows(pilih)

    print(f"tersimpan: {keluar}")
    print(f"  {len(tabel)} tabel ditemukan, dipakai tabel ke-{a.index}")
    print(f"  {len(pilih)} baris, {len(pilih[0])} kolom")
    print("  disimpan dengan BOM supaya Excel membaca huruf beraksen dengan benar")


# ----------------------------------------------------------------- ics

def urai_tanggal(s):
    for pola in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s.strip(), pola)
        except ValueError:
            continue
    return None


def cmd_ics(a):
    f = Path(a.sumber)
    if not f.exists():
        sys.exit(f"berkas tidak ada: {f}")

    acara = []
    for tabel in tabel_markdown(f.read_text(encoding="utf-8")):
        if not tabel:
            continue
        kepala = [k.lower() for k in tabel[0]]
        i_tgl = next((i for i, k in enumerate(kepala) if "tanggal" in k or "date" in k), None)
        i_jdl = next((i for i, k in enumerate(kepala) if "judul" in k or "title" in k), None)
        if i_tgl is None or i_jdl is None:
            continue
        for baris in tabel[1:]:
            if len(baris) <= max(i_tgl, i_jdl):
                continue
            tgl = urai_tanggal(baris[i_tgl])
            if not tgl:
                continue
            acara.append((tgl, baris[i_jdl], " | ".join(baris)))

    if not acara:
        sys.exit("tidak ada baris dengan kolom tanggal dan judul yang bisa dibaca.")

    baris = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//MasKonten//ID", "CALSCALE:GREGORIAN"]
    for i, (tgl, judul, catatan) in enumerate(acara, 1):
        mulai = tgl.strftime("%Y%m%d")
        selesai = (tgl + timedelta(days=1)).strftime("%Y%m%d")
        aman = judul.replace(",", "\\,").replace(";", "\\;")
        baris += [
            "BEGIN:VEVENT",
            f"UID:maskonten-{mulai}-{i}@maskonten",
            f"DTSTAMP:{datetime.now().strftime('%Y%m%dT%H%M%S')}",
            f"DTSTART;VALUE=DATE:{mulai}",
            f"DTEND;VALUE=DATE:{selesai}",
            f"SUMMARY:{aman}",
            f"DESCRIPTION:{catatan.replace(',', ' ')}",
            "END:VEVENT",
        ]
    baris.append("END:VCALENDAR")

    keluar = Path(a.out)
    keluar.parent.mkdir(parents=True, exist_ok=True)
    keluar.write_text("\r\n".join(baris) + "\r\n", encoding="utf-8")
    print(f"tersimpan: {keluar}")
    print(f"  {len(acara)} jadwal")
    print("  bisa diimpor ke Google Calendar lewat menu impor")


# ----------------------------------------------------------------- pdf

def cmd_pdf(a):
    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow belum terpasang. jalankan: pip install pillow")

    sumber = Path(a.sumber)
    if sumber.is_dir():
        berkas = sorted(p for p in sumber.iterdir()
                        if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    else:
        berkas = [sumber]

    if not berkas:
        sys.exit(f"tidak ada gambar di {sumber}")

    halaman = []
    for p in berkas:
        img = Image.open(p).convert("RGB")
        if a.width and img.width > a.width:
            img = img.resize((a.width, round(img.height * a.width / img.width)), Image.LANCZOS)
        halaman.append(img)

    keluar = Path(a.out)
    keluar.parent.mkdir(parents=True, exist_ok=True)
    halaman[0].save(keluar, "PDF", save_all=True, append_images=halaman[1:],
                    resolution=a.dpi)

    kb = keluar.stat().st_size // 1024
    print(f"tersimpan: {keluar}")
    print(f"  {len(halaman)} halaman, {kb} KB")


# ----------------------------------------------------------------- cli

def main():
    p = argparse.ArgumentParser(description="ekspor MasKonten")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("csv", help="tabel markdown jadi CSV")
    s.add_argument("sumber")
    s.add_argument("--out", required=True)
    s.add_argument("--index", type=int, default=0, help="tabel ke berapa, mulai dari 0")
    s.set_defaults(fungsi=cmd_csv)

    s = sub.add_parser("ics", help="kalender konten jadi berkas kalender")
    s.add_argument("sumber")
    s.add_argument("--out", required=True)
    s.set_defaults(fungsi=cmd_ics)

    s = sub.add_parser("pdf", help="gabung PNG jadi satu PDF")
    s.add_argument("sumber", help="folder gambar atau satu berkas")
    s.add_argument("--out", required=True)
    s.add_argument("--width", type=int, default=1080)
    s.add_argument("--dpi", type=float, default=150)
    s.set_defaults(fungsi=cmd_pdf)

    a = p.parse_args()
    a.fungsi(a)


if __name__ == "__main__":
    main()
