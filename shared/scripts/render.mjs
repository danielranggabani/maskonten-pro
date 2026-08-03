// Render tiap <section id="pN"> di sebuah file HTML jadi PNG.
//
// Pakai:
//   node render.mjs <file.html> <folder-keluaran> [jumlah] [awalan-id]
//
// Contoh:
//   node render.mjs content/mitos/slides.html content/mitos/output 8
//   node render.mjs style/_uji/covers.html style/_uji/out 10 p
//
// Butuh: npm install playwright && npx playwright install chromium

import { chromium } from "playwright";
import path from "node:path";
import fs from "node:fs";

const [, , htmlArg, outArg, countArg = "8", prefixArg = "p"] = process.argv;

if (!htmlArg || !outArg) {
  console.error("pakai: node render.mjs <file.html> <folder-keluaran> [jumlah] [awalan-id]");
  process.exit(1);
}

const htmlPath = path.resolve(htmlArg);
const outDir = path.resolve(outArg);
const count = Number(countArg);

if (!fs.existsSync(htmlPath)) {
  console.error(`file tidak ditemukan: ${htmlPath}`);
  process.exit(1);
}

fs.mkdirSync(outDir, { recursive: true });

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width: 1240, height: 1500 },
  deviceScaleFactor: 1,
});

await page.goto("file://" + htmlPath, { waitUntil: "load" });

// tunggu font web selesai dimuat, kalau tidak hasilnya pakai font bawaan sistem
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(1200);

let ok = 0;
for (let i = 1; i <= count; i++) {
  const id = `${prefixArg}${i}`;
  const el = page.locator("#" + id);
  if ((await el.count()) === 0) {
    console.warn(`lewat: #${id} tidak ada di halaman`);
    continue;
  }
  const name = String(i).padStart(2, "0") + ".png";
  await el.screenshot({ path: path.join(outDir, name) });
  console.log("jadi", name);
  ok++;
}

await browser.close();

if (ok === 0) {
  console.error("tidak ada yang dirender. periksa id section, harusnya p1, p2, dan seterusnya");
  process.exit(1);
}
console.log(`selesai, ${ok} gambar di ${outDir}`);
