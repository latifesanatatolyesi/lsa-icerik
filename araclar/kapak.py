#!/usr/bin/env python3
"""Gelişim yazısı kapak görseli (1200x675 JPEG), sitedeki tipografik kapaklarla aynı düzende.

Kullanım:  python3 araclar/kapak.py <adres> "<Başlık>" "<Kategori>"
Çıktı:     gorsel/<adres>.jpg
Kategori örnekleri: Diksiyon, Konservatuvar, Oyunculuk, İletişim, Türkçe, Sözlük
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

KOK = os.path.dirname(os.path.abspath(__file__))
F = lambda n: os.path.join(KOK, 'fonts', n)
W, H = 1200, 675
BG, INK, RED, GREY = (243, 233, 224), (28, 23, 23), (138, 15, 20), (106, 93, 87)


def yukle(ad, boyut, **eksen):
    f = ImageFont.truetype(F(ad), boyut)
    try:
        f.set_variation_by_axes([eksen[a] for a in ('opsz', 'wght') if a in eksen] if 'opsz' in eksen else [eksen['wght']])
    except Exception:
        pass
    return f


class Yazi:
    """Latin ve latin-ext alt kümelerini harf harf seçerek Türkçe karakterleri doğru çizer."""

    def __init__(self, ana, ek, boyut, **eksen):
        self.f = [yukle(ana, boyut, **eksen), yukle(ek, boyut, **eksen)]
        from fontTools.ttLib import TTFont
        self.cmap = [set(TTFont(F(ana))['cmap'].getBestCmap()), set(TTFont(F(ek))['cmap'].getBestCmap())]

    def sec(self, ch):
        return self.f[0] if ord(ch) in self.cmap[0] or ord(ch) not in self.cmap[1] else self.f[1]

    def genislik(self, s, iz=0):
        return sum(self.sec(c).getlength(c) + iz for c in s) - (iz if s else 0)

    def ciz(self, d, xy, s, renk, iz=0):
        x, y = xy
        for c in s:
            f = self.sec(c); d.text((x, y), c, font=f, fill=renk); x += f.getlength(c) + iz
        return x


def tr_upper(s):
    return s.replace('i', 'İ').replace('ı', 'I').upper()


def sar(yazi, metin, en):
    satir, out = '', []
    for k in metin.split():
        deneme = (satir + ' ' + k).strip()
        if yazi.genislik(deneme) <= en or not satir:
            satir = deneme
        else:
            out.append(satir); satir = k
    if satir: out.append(satir)
    return out


def kapak(adres, baslik, kategori, cikti=None):
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    kick = Yazi('Manrope.ttf', 'Manrope-ext.ttf', 21, wght=700)
    x = kick.ciz(d, (86, 86), tr_upper('Gelişim Yazıları'), RED, iz=2.2)
    kat = Yazi('Fraunces-Italic.ttf', 'Fraunces-Italic-ext.ttf', 27, opsz=72, wght=400)
    kat.ciz(d, (x + 14, 80), '· ' + kategori, GREY)
    for boyut in (66, 60, 54, 48, 44):
        t = Yazi('Fraunces.ttf', 'Fraunces-ext.ttf', boyut, opsz=40, wght=420)
        satirlar = sar(t, baslik, 980)
        if len(satirlar) <= 4: break
    y = 148
    for s in satirlar:
        t.ciz(d, (84, y), s, INK); y += int(boyut * 1.18)
    d.line([(86, 576), (140, 576)], fill=RED, width=4)
    alt = Yazi('Manrope.ttf', 'Manrope-ext.ttf', 22, wght=500)
    alt.ciz(d, (158, 562), 'Latife Sanat Atölyesi', INK)
    site = Yazi('Fraunces-Italic.ttf', 'Fraunces-Italic-ext.ttf', 24, opsz=72, wght=400)
    s = 'latifesanatatolyesi.com'; site.ciz(d, (W - 86 - site.genislik(s), 560), s, GREY)
    cikti = cikti or os.path.join(os.path.dirname(KOK), 'gorsel', adres + '.jpg')
    os.makedirs(os.path.dirname(cikti), exist_ok=True)
    im.save(cikti, 'JPEG', quality=86)
    return cikti


if __name__ == '__main__':
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    print(kapak(sys.argv[1], sys.argv[2], sys.argv[3]))
