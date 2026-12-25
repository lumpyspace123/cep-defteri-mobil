"""Cep Defteri'nin telefon paketleri için simge, açılış ekranı ve bildirim simgelerini üretir.

Kaynak: ../cep-defteri/icons/icon-512.png (₺ işaretinin şekli buradan alınır,
çizgiler ve kırmızı çubuk aynı ölçülerle yeniden çizilir).
Çalıştırma: python scripts/make-assets.py
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '..', 'cep-defteri', 'icons', 'icon-512.png')
RES = os.path.join(ROOT, 'android', 'app', 'src', 'main', 'res')
IOS = os.path.join(ROOT, 'ios', 'App', 'App', 'Assets.xcassets')
STORE = os.path.join(ROOT, 'store')

NAVY = (29, 43, 54)
LINE = (51, 72, 90)
RED = (224, 83, 63)
WHITE = (255, 255, 255)
LINE_Y = [0.3008, 0.4200, 0.5410, 0.6602, 0.7803]   # çizgilerin ortası, simge boyuna oranla
LINE_T = 0.0110                                      # çizgi kalınlığı
BAR = (176 / 512, 361 / 512, 336 / 512, 377 / 512)  # kırmızı çubuk
SS = 4                                               # kenar yumuşatma için büyük çizip küçültme


def glyph_mask():
    """icon-512'deki beyaz ₺ işaretini 2048 piksellik keskin bir maskeye çevirir."""
    im = Image.open(SRC).convert('RGB')
    r, g, b = im.split()
    m = Image.eval(Image.merge('RGB', (r, g, b)).convert('L'), lambda v: 0)
    px, mp = im.load(), m.load()
    for y in range(im.height):
        for x in range(im.width):
            pr, pg, pb = px[x, y]
            if not (pr > 150 and pg < 130):  # kırmızı çubuk hariç
                # beyazlık oranı: arka plan (lacivert/çizgi) 0, saf beyaz 255
                mp[x, y] = max(0, min(255, int((min(pr, pg, pb) - 60) * 255 / (255 - 60))))
    big = m.resize((2048, 2048), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
    return big.point(lambda v: 255 if v >= 128 else 0)


GLYPH = glyph_mask()


def draw_icon(size, *, bg=True, lines=True, glyph=True, bar=True, scale=1.0, glyph_color=WHITE,
              line_span=None):
    """Simgeyi çizer. scale<1 ise içerik ortada küçülür (Android katmanlı simge için)."""
    S = size * SS
    im = Image.new('RGBA', (S, S), NAVY + (255,) if bg else (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    k = S * scale  # içeriğin çizildiği kutunun boyu

    def Y(v):
        return c + (v - 0.5) * k

    def X(v):
        return c + (v - 0.5) * k

    if lines:
        ys = list(LINE_Y)
        if line_span:  # çizgileri kutunun dışına da aynı aralıkla uzat
            step = LINE_Y[1] - LINE_Y[0]
            lo, hi = ys[0], ys[-1]
            while Y(lo - step) > -k * 0.1:
                lo -= step; ys.insert(0, lo)
            while Y(hi + step) < S + k * 0.1:
                hi += step; ys.append(hi)
        t = LINE_T * k
        for v in ys:
            d.rectangle([0, Y(v) - t / 2, S, Y(v) + t / 2], fill=LINE + (255,))
    if bar:
        x0, y0, x1, y1 = X(BAR[0]), Y(BAR[1]), X(BAR[2]), Y(BAR[3])
        d.rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) / 2, fill=RED + (255,))
    if glyph:
        gm = GLYPH.resize((int(round(k)), int(round(k))), Image.LANCZOS)
        layer = Image.new('RGBA', gm.size, glyph_color + (255,))
        off = int(round(c - k / 2))
        im.paste(layer, (off, off), gm)
    return im.resize((size, size), Image.LANCZOS)


def save(img, path, *, rgb=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    (img.convert('RGB') if rgb else img).save(path, optimize=True)


def round_mask(img):
    m = Image.new('L', (img.width * SS, img.height * SS), 0)
    ImageDraw.Draw(m).ellipse([0, 0, m.width - 1, m.height - 1], fill=255)
    m = m.resize(img.size, Image.LANCZOS)
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(img, (0, 0), m)
    return out


def splash(w, h):
    im = Image.new('RGB', (w, h), WHITE)
    s = int(min(w, h) * 0.28)
    ic = draw_icon(s)
    # yuvarlatılmış kare simge
    m = Image.new('L', (s * SS, s * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, s * SS - 1, s * SS - 1], radius=s * SS * 0.22, fill=255)
    m = m.resize((s, s), Image.LANCZOS)
    im.paste(ic, ((w - s) // 2, (h - s) // 2), m)
    return im


def main():
    dens = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
    for name, f in dens.items():
        mip = os.path.join(RES, f'mipmap-{name}')
        full = draw_icon(int(48 * f))
        save(full, os.path.join(mip, 'ic_launcher.png'))
        save(round_mask(full), os.path.join(mip, 'ic_launcher_round.png'))
        L = int(108 * f)
        # katmanlı simge: görünen alan 108'in ortadaki 72'si
        save(draw_icon(L, bg=True, glyph=False, bar=False, scale=72 / 108),
             os.path.join(mip, 'ic_launcher_background.png'), rgb=True)
        save(draw_icon(L, bg=False, lines=False, scale=72 / 108), os.path.join(mip, 'ic_launcher_foreground.png'))
        save(draw_icon(L, bg=False, lines=False, bar=False, scale=72 / 108),
             os.path.join(mip, 'ic_launcher_monochrome.png'))
        # bildirim simgesi: şeffaf zemin üzerinde beyaz ₺
        n = int(24 * f)
        save(draw_icon(n, bg=False, lines=False, bar=False, scale=1.45), os.path.join(RES, f'drawable-{name}', 'ic_stat_cep.png'))
    # Android açılış görselleri (eski sürümler için), mevcut boyutlarla
    for dirpath, _, files in os.walk(RES):
        for fn in files:
            if fn == 'splash.png':
                p = os.path.join(dirpath, fn)
                w, h = Image.open(p).size
                save(splash(w, h), p, rgb=True)
    # iPhone
    save(draw_icon(1024), os.path.join(IOS, 'AppIcon.appiconset', 'AppIcon-512@2x.png'), rgb=True)
    for fn in ('splash-2732x2732.png', 'splash-2732x2732-1.png', 'splash-2732x2732-2.png'):
        save(splash(2732, 2732), os.path.join(IOS, 'Splash.imageset', fn), rgb=True)
    # Mağaza görselleri
    save(draw_icon(512), os.path.join(STORE, 'google-play-simge-512.png'), rgb=True)
    save(draw_icon(1024), os.path.join(STORE, 'app-store-simge-1024.png'), rgb=True)
    print('Görseller üretildi.')


if __name__ == '__main__':
    sys.exit(main())
