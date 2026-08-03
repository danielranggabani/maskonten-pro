// Ubah halaman HTML jadi PDF lewat peramban.
//
// Dipakai untuk laporan dan kalender, yang hasil utamanya HTML.
// Untuk menggabung PNG carousel jadi PDF, pakai export.py pdf.
//
// Pakai:
//   node export-pdf.mjs <file.html> <keluaran.pdf> [ukuran]
//   node export-pdf.mjs report/2026-08.html report/2026-08.pdf A4
//   node export-pdf.mjs plan/kalender.html plan/kalender.pdf A4-landscape

import { chromium } from "playwright";
import path from "node:path";
import fs from "node:fs";

const [, , htmlArg, outArg, ukuranArg = "A4"] = process.argv;

if (!htmlArg || !outArg) {
  console.error("pakai: node export-pdf.mjs <file.html> <keluaran.pdf> [A4|A4-landscape|Letter]");
  process.exit(1);
}

const htmlPath = path.resolve(htmlArg);
if (!fs.existsSync(htmlPath)) {
  console.error(`file tidak ditemukan: ${htmlPath}`);
  process.exit(1);
}

const outPath = path.resolve(outArg);
fs.mkdirSync(path.dirname(outPath), { recursive: true });

const landscape = ukuranArg.endsWith("-landscape");
const format = ukuranArg.replace("-landscape", "");

const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto("file://" + htmlPath, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(900);

await page.pdf({
  path: outPath,
  format,
  landscape,
  printBackground: true,
  margin: { top: "14mm", right: "12mm", bottom: "14mm", left: "12mm" },
});

await browser.close();

const kb = Math.round(fs.statSync(outPath).size / 1024);
console.log(`tersimpan: ${outPath}`);
console.log(`  ${format}${landscape ? " melintang" : ""}, ${kb} KB`);
