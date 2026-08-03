// Periksa satu slide: ada elemen yang keluar kanvas, atau saling tabrakan.
//
// Pakai:
//   node check-layout.mjs <file.html> <id-slide>
//   node check-layout.mjs content/mitos/slides.html p3
//
// Keluar dengan kode 1 kalau ada elemen keluar kanvas, supaya bisa dipakai
// sebagai gerbang mutu sebelum ekspor.

import { chromium } from "playwright";
import path from "node:path";
import fs from "node:fs";

const [, , htmlArg, idArg] = process.argv;

if (!htmlArg || !idArg) {
  console.error("pakai: node check-layout.mjs <file.html> <id-slide>");
  process.exit(1);
}

const htmlPath = path.resolve(htmlArg);
if (!fs.existsSync(htmlPath)) {
  console.error(`file tidak ditemukan: ${htmlPath}`);
  process.exit(1);
}

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1240, height: 1500 } });
await page.goto("file://" + htmlPath, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(1000);

const laporan = await page.evaluate((id) => {
  const slide = document.getElementById(id);
  if (!slide) return null;

  const kanvas = slide.getBoundingClientRect();

  // elemen yang dianggap punya isi, bukan pembungkus atau hiasan
  const abaikan = ["SVG", "PATH", "BR", "B", "I", "EM", "STRONG", "SPAN", "LINE",
                   "CIRCLE", "RECT", "POLYGON", "TEXT", "G"];

  const nodes = [...slide.querySelectorAll("*")].filter((el) => {
    if (abaikan.includes(el.tagName)) return false;
    const r = el.getBoundingClientRect();
    if (r.width < 5 || r.height < 5) return false;
    const s = getComputedStyle(el);
    if (s.visibility === "hidden" || s.opacity === "0") return false;
    return true;
  });

  const kotak = nodes.map((el) => {
    const r = el.getBoundingClientRect();
    return {
      tag: el.tagName.toLowerCase(),
      nama: el.className?.toString?.().slice(0, 40) || el.getAttribute("src") || "",
      x: Math.round(r.left - kanvas.left),
      y: Math.round(r.top - kanvas.top),
      w: Math.round(r.width),
      h: Math.round(r.height),
      // elemen yang isinya teks, tabrakannya lebih berbahaya
      teks: el.children.length === 0 && (el.textContent || "").trim().length > 0,
    };
  });

  const keluar = kotak.filter(
    (b) => b.x < -1 || b.y < -1 || b.x + b.w > kanvas.width + 1 || b.y + b.h > kanvas.height + 1
  );

  const tabrakan = [];
  for (let i = 0; i < kotak.length; i++) {
    for (let j = i + 1; j < kotak.length; j++) {
      if (nodes[i].contains(nodes[j]) || nodes[j].contains(nodes[i])) continue;
      const a = kotak[i], b = kotak[j];
      const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x);
      const oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
      if (ox > 3 && oy > 3) {
        tabrakan.push({ a: a.nama || a.tag, b: b.nama || b.tag, ox, oy,
                        teks: a.teks && b.teks });
      }
    }
  }

  return { ukuran: { w: kanvas.width, h: kanvas.height }, keluar, tabrakan };
}, idArg);

await browser.close();

if (!laporan) {
  console.error(`slide #${idArg} tidak ditemukan`);
  process.exit(1);
}

console.log(`slide #${idArg}  kanvas ${laporan.ukuran.w}x${laporan.ukuran.h}`);

console.log(`\nKELUAR KANVAS: ${laporan.keluar.length}`);
laporan.keluar.forEach((o) =>
  console.log(`   ${o.nama || o.tag}  di ${o.x},${o.y} ukuran ${o.w}x${o.h}`)
);

const tabrakanTeks = laporan.tabrakan.filter((t) => t.teks);
const tabrakanLain = laporan.tabrakan.filter((t) => !t.teks);

console.log(`\nTEKS MENIMPA TEKS: ${tabrakanTeks.length}   <-- ini yang wajib nol`);
tabrakanTeks.forEach((t) => console.log(`   "${t.a}" x "${t.b}"  ${t.ox}x${t.oy}px`));

console.log(`\nTUMPANG TINDIH LAIN: ${tabrakanLain.length}   (sering memang disengaja)`);
tabrakanLain.slice(0, 8).forEach((t) => console.log(`   "${t.a}" x "${t.b}"  ${t.ox}x${t.oy}px`));
if (tabrakanLain.length > 8) console.log(`   dan ${tabrakanLain.length - 8} lainnya`);

if (laporan.keluar.length > 0 || tabrakanTeks.length > 0) {
  console.log("\nBELUM LOLOS. perbaiki dulu sebelum ekspor.");
  process.exit(1);
}
console.log("\nLOLOS.");
