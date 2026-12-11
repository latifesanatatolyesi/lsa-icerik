#!/usr/bin/env python3
"""instagram.txt'teki videoları sözlükteki kelimelerle eşler ve eksik bağlantılar için
video düzeltme paketi yazar (duzeltme/<bugün>-video.json).

Bir bağlantı daha önce bir pakette (gelen/*.json → video) ya da bir düzeltmede
(duzeltme/*.json → alanlar.video) aynı kelimeye yazılmışsa tekrar yazılmaz.
Listede olup sözlükte henüz olmayan kelimeler yalnız raporlanır; onları içerik görevi ekler.

Kullanım: python3 araclar/video_esle.py [--yaz]
  --yaz olmadan yalnız ne yapacağını gösterir.
"""
import glob, json, os, re, subprocess, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TR = str.maketrans({'ç': 'c', 'ğ': 'g', 'ı': 'i', 'ö': 'o', 'ş': 's', 'ü': 'u', 'â': 'a', 'î': 'i', 'û': 'u',
                    'Ç': 'c', 'Ğ': 'g', 'I': 'i', 'İ': 'i', 'Ö': 'o', 'Ş': 's', 'Ü': 'u', 'Â': 'a', 'Î': 'i', 'Û': 'u'})


def adres(k):
    s = k.translate(TR).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def oku(yol):
    try:
        return json.load(open(yol, encoding='utf-8'))
    except Exception:
        return {}


def main():
    yaz = '--yaz' in sys.argv
    liste = {}
    for satir in open(os.path.join(KOK, 'instagram.txt'), encoding='utf-8'):
        satir = satir.strip()
        if not satir or satir.startswith('#') or '|' not in satir:
            continue
        k, url = [x.strip() for x in satir.split('|', 1)]
        if k and re.match(r'^https://(www\.)?instagram\.com/', url):
            liste[adres(k)] = (k, url)

    sitede = {adres(k) for k in oku(os.path.join(KOK, 'mevcut.json')).get('kelimeler', [])}
    bagli = {}  # adres -> video (repodaki son bilinen)
    for p in sorted(glob.glob(os.path.join(KOK, 'gelen', '*.json'))):
        for w in oku(p).get('kelimeler', []) or []:
            a = adres(w.get('k', ''))
            sitede.add(a)
            if w.get('video'):
                bagli[a] = w['video']
    for p in sorted(glob.glob(os.path.join(KOK, 'duzeltme', '*.json'))):
        for d in oku(p).get('duzeltmeler', []) or []:
            if d.get('tur', 'kelime') == 'kelime' and 'video' in (d.get('alanlar') or {}):
                bagli[d.get('adres')] = d['alanlar']['video']

    eklenecek, sozlukte_yok = [], []
    for a, (k, url) in liste.items():
        if a not in sitede:
            sozlukte_yok.append(k)
        elif bagli.get(a) != url:
            eklenecek.append({'tur': 'kelime', 'adres': a, 'alanlar': {'video': url},
                              'neden': f'Atölyenin Instagram listesinde (instagram.txt) "{k}" videosu var; kelimeye bağlandı.'})

    print(f'Listede {len(liste)} video; bağlanacak {len(eklenecek)}; sözlükte henüz olmayan {len(sozlukte_yok)}.')
    for d in eklenecek:
        print('  +', d['adres'], d['alanlar']['video'])
    if sozlukte_yok:
        print('  Sözlükte henüz yok (içerik görevi ekleyecek):', ', '.join(sozlukte_yok))
    if not (yaz and eklenecek):
        return
    bugun = subprocess.run(['date', '+%F'], capture_output=True, text=True,
                           env={**os.environ, 'TZ': 'Europe/Istanbul'}).stdout.strip()
    yol = os.path.join(KOK, 'duzeltme', f'{bugun}-video.json')
    n = 2
    while os.path.exists(yol):
        yol = os.path.join(KOK, 'duzeltme', f'{bugun}-video-{n}.json'); n += 1
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    json.dump({'rapor': 'instagram.txt', 'duzeltmeler': eklenecek, 'uygulanmayanlar': []},
              open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('Yazıldı:', os.path.relpath(yol, KOK))


if __name__ == '__main__':
    main()
