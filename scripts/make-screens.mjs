// Mağaza ekran görüntülerini ve Google Play tanıtım görselini üretir.
// Uygulamayı örnek verilerle, telefon uygulamasıymış gibi (bildirim bölümü açık) açar ve
// her bölümün görüntüsünü alır. Bilgisayardaki Chrome ya da Edge kullanılır.
// Yerel sunucu gerekir: http://localhost:8765 (cep-defteri klasörü). Çalıştırma: node scripts/make-screens.mjs
import { readFileSync, writeFileSync, mkdirSync, rmSync, existsSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import puppeteer from 'puppeteer-core';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const WEB = resolve(ROOT, '..', 'cep-defteri');
const OUT = resolve(ROOT, 'store', 'ekran-goruntuleri');
const BASE = process.env.CEP_URL || 'http://localhost:8765';
const CHROME = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome',
].find((p) => existsSync(p));

const HEAD = readFileSync(resolve(ROOT, 'scripts', 'ekran', 'head.html'), 'utf8');
const TAIL = readFileSync(resolve(ROOT, 'scripts', 'ekran', 'tail.html'), 'utf8');
const PROMO = readFileSync(resolve(ROOT, 'scripts', 'ekran', 'tanitim.html'), 'utf8');

const SCENES = [['01-harcamalar', 'harcama'], ['02-harcama-ekle', 'hizli'], ['03-taksitler', 'taksit'],
  ['04-enflasyonum', 'enf'], ['05-eridi-mi', 'erime'], ['06-hatirlatmalar', 'hatirlat']];
const SIZES = {
  'app-store-6.9-inc': { width: 430, height: 932, deviceScaleFactor: 3 },     // 1290 x 2796
  'google-play-telefon': { width: 432, height: 768, deviceScaleFactor: 2.5 }, // 1080 x 1920
};

let html = readFileSync(resolve(WEB, 'index.html'), 'utf8');
if (!html.includes('<script src="tufe.js"></script>') || !html.includes('<script src="app.js"></script>')) throw new Error('index.html beklenen biçimde değil');
html = html.replace('<script src="tufe.js"></script>', HEAD + '<script src="tufe.js"></script>')
  .replace('<script src="app.js"></script>', '<script src="app.js"></script>\n' + TAIL);
const harness = resolve(WEB, '_ekran.html');
writeFileSync(harness, html);

const browser = await puppeteer.launch({ executablePath: CHROME, headless: true });
try {
  const page = await browser.newPage();
  for (const [folder, vp] of Object.entries(SIZES)) {
    mkdirSync(resolve(OUT, folder), { recursive: true });
    await page.setViewport({ ...vp, isMobile: true, hasTouch: true });
    for (const [name, s] of SCENES) {
      await page.goto(`${BASE}/_ekran.html?s=${s}`, { waitUntil: 'load' });
      await new Promise((r) => setTimeout(r, 600));
      await page.screenshot({ path: resolve(OUT, folder, name + '.png') });
    }
  }
  const promoDir = resolve(ROOT, 'store', '.tanitim');
  mkdirSync(promoDir, { recursive: true });
  writeFileSync(resolve(promoDir, 'icon.png'), readFileSync(resolve(ROOT, 'store', 'google-play-simge-512.png')));
  writeFileSync(resolve(promoDir, 'promo.html'), PROMO);
  await page.setViewport({ width: 1024, height: 500, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(resolve(promoDir, 'promo.html')).href, { waitUntil: 'load' });
  await page.screenshot({ path: resolve(ROOT, 'store', 'google-play-tanitim-1024x500.png') });
  rmSync(promoDir, { recursive: true, force: true });
} finally {
  await browser.close();
  rmSync(harness, { force: true });
}
console.log('Ekran görüntüleri hazır:', OUT);
