// Uygulamanın web dosyalarını (cep-defteri deposu) telefon paketinin içine kopyalar.
// Kaynak: CEP_WEB ortam değişkeni ya da yan klasördeki ../cep-defteri
import { cpSync, rmSync, existsSync } from 'node:fs';
import { resolve, basename } from 'node:path';

const src = resolve(process.env.CEP_WEB || '../cep-defteri');
const dst = resolve('www');
if (!existsSync(resolve(src, 'index.html'))) {
  console.error(`Web dosyaları bulunamadı: ${src}`);
  process.exit(1);
}
const skip = new Set(['.git', '.github', '.gitignore', '.nojekyll', '_native-test.html', 'sw.js']);
rmSync(dst, { recursive: true, force: true });
cpSync(src, dst, { recursive: true, filter: (p) => !skip.has(basename(p)) });
console.log(`Kopyalandı: ${src} -> ${dst}`);
