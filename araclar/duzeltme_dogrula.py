#!/usr/bin/env python3
"""Dedektif raporu (denetim/*.json) ya da düzeltme paketi (duzeltme/*.json) biçim denetimi.

Kullanım: python3 araclar/duzeltme_dogrula.py denetim/2026-12-12.json
          python3 araclar/duzeltme_dogrula.py duzeltme/2026-12-12-x.json
"""
import json, os, re, sys

ALAN = {
    'kelime': {'h', 't', 'koken_dil', 'tema', 'kok', 'aile', 'a', 'o', 'zincir', 'hikaye', 'd', 'yanlis', 'akraba', 'kaynak', 'video'},
    'siir': {'telif', 'metin', 'kaynak', 'ipucu', 'sozluk', 'ceviri', 'yil'},
    'tirat': {'telif', 'metin', 'kaynak', 'ipucu', 'baglam', 'ceviri'},
}
H = []


def adres_ok(a):
    return isinstance(a, str) and re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a or '')


def main():
    yol = sys.argv[1]
    D = json.load(open(yol, encoding='utf-8'))
    if not re.match(r'^\d{4}-\d{2}-\d{2}[a-z0-9-]*\.json$', os.path.basename(yol)): H.append('Dosya adı YYYY-AA-GG….json olmalı.')
    if '/denetim/' in '/' + yol or yol.startswith('denetim'):
        for i, b in enumerate(D.get('bulgular', [])):
            ad = f'Bulgu {i + 1} ({b.get("kelime")})'
            if b.get('tur') not in ('hata', 'derinlik', 'aile'): H.append(f'{ad}: tur hata/derinlik/aile olmalı.')
            if not adres_ok(b.get('adres')): H.append(f'{ad}: adres küçük harf, Türkçe karaktersiz, tireli olmalı.')
            if not (b.get('aciklama') or '').strip(): H.append(f'{ad}: aciklama boş.')
            if not b.get('kaynaklar'): H.append(f'{ad}: en az bir kaynak gerekli.')
            for k in (b.get('alanlar') or {}):
                if k not in ALAN['kelime']: H.append(f'{ad}: "{k}" düzeltilebilir bir alan değil.')
        if D.get('bulgular') and 'DUZELTME.md' not in (D.get('duzeltme_promptu') or ''): H.append('duzeltme_promptu kalıba uygun değil.')
    else:
        for i, x in enumerate(D.get('duzeltmeler', [])):
            ad = f'Düzeltme {i + 1} ({x.get("adres")})'
            t = x.get('tur', 'kelime')
            if t not in ALAN: H.append(f'{ad}: tur kelime/siir/tirat olmalı.'); continue
            if not adres_ok(x.get('adres')): H.append(f'{ad}: adres geçersiz.')
            al = x.get('alanlar') or {}
            if not al: H.append(f'{ad}: alanlar boş.')
            for k in al:
                if k not in ALAN[t]: H.append(f'{ad}: "{k}" bu türde düzeltilebilir alan değil.')
            if 'zincir' in al and (not isinstance(al['zincir'], list) or not all(isinstance(p, list) and len(p) == 2 for p in al['zincir'])): H.append(f'{ad}: zincir [["dil/dönem", "biçim ve anlam"], …] olmalı.')
            if 'video' in al and al['video'] and not re.match(r'^https://(www\.)?instagram\.com/', al['video']): H.append(f'{ad}: video yalnız Instagram bağlantısı olabilir.')
            if al.get('telif') == 'Tam metin (telifsiz)' and not (al.get('metin') or '').strip(): H.append(f'{ad}: tam metne çevriliyorsa metin de verilmeli.')
            if not (x.get('neden') or '').strip(): H.append(f'{ad}: neden (kısa açıklama ve kaynak) yazılmalı.')
    for h in H: print('HATA:', h)
    if H: print(f'{len(H)} hata.'); sys.exit(1)
    print('Tamam.')


if __name__ == '__main__':
    main()
