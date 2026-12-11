#!/usr/bin/env python3
"""Günlük paketi denetler; sorun yoksa mevcut.json'a işler.

Kullanım:
  python3 araclar/dogrula.py gelen/2026-12-12.json            # yalnız denetle
  python3 araclar/dogrula.py gelen/2026-12-12.json --kaydet   # denetle + mevcut.json'u güncelle
Çıkış kodu 0 = paket gönderilebilir. Her HATA düzeltilmeden paket gönderilmez.
"""
import json, os, re, sys, unicodedata, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YIL = datetime.date.today().year
TELIF_SINIR = YIL - 71  # Türkiye: yazar ölümünden sonraki 70 yıl dolmuş olmalı

TIRAT_DONEM = ['Antik', 'Klasik', 'Modern', 'Türk tiyatrosu']
SIIR_DONEM = ['Halk şiiri', 'Divan şiiri', 'Tanzimat', 'Servet-i Fünun ve Fecr-i Âti', 'Millî Edebiyat', 'Cumhuriyet dönemi', 'Dünya şiiri']
SIIR_TEMA = ['Aşk', 'Doğa', 'Vatan ve toplum', 'Ölüm ve hüzün', 'Gurbet ve özlem', 'Umut ve direnç', 'İnsan ve hayat', 'İnanç ve tasavvuf', 'Mizah']
SIIR_TON = ['Lirik', 'Coşkulu', 'Hüzünlü', 'Epik', 'Dramatik', 'Mizahi', 'Didaktik']
SIIR_BICIM = ['Hece ölçüsü', 'Aruz ölçüsü', 'Serbest', 'Halk nazmı (koşma, semai)', 'Çeviri']
KELIME_DIL = ['Türkçe', 'Arapça', 'Farsça', 'Fransızca', 'İtalyanca', 'Yunanca', 'Latince', 'İngilizce', 'Almanca', 'Moğolca', 'Ermenice', 'İspanyolca', 'Diğer']
KELIME_TEMA = ['Duygu ve karakter', 'Beden ve sağlık', 'Aile ve akrabalık', 'Yeme içme', 'Ev ve gündelik hayat', 'Toplum ve hukuk', 'Meslek ve iş', 'Sahne, ses ve söz', 'Doğa ve hayvanlar', 'Halk dili ve argo', 'Sık karıştırılanlar', 'Yer ve isimler']
TUR = ['isim', 'fiil', 'sıfat', 'zamir', 'zarf', 'ünlem', 'bağlaç', 'edat', 'deyim', 'özel ad']

H, U = [], []
hata = lambda s: H.append(s)
uyari = lambda s: U.append(s)


def slug(s):
    s = s.replace('ı', 'i').replace('İ', 'i').lower()
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def metin(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip()


def kelime_say(h):
    return len(metin(h).split())


def sec(d, k, liste, ad):
    if d.get(k, '') not in liste:
        hata(f'{ad}: "{k}" alanı şu değerlerden biri olmalı: {", ".join(liste)} (gelen: {d.get(k)!r})')


def telif(d, ad, alan='_yazar_olum'):
    v = d.get(alan)
    if not isinstance(v, int):
        hata(f'{ad}: "{alan}" (yazarın ölüm yılı, sayı) zorunlu; telif denetimi için gerekli.')
    elif v > TELIF_SINIR:
        hata(f'{ad}: yazar {v} yılında ölmüş; metin telifli ({TELIF_SINIR} ve öncesi olmalı). Bu eser seçilemez.')
    c = (d.get('ceviri') or '').strip()
    if c and not c.startswith('LSA çevirisi'):
        cv = d.get('_cevirmen_olum')
        if not isinstance(cv, int) or cv > TELIF_SINIR:
            hata(f'{ad}: çeviri "LSA çevirisi" değilse çevirmenin ölüm yılı ({TELIF_SINIR} ve öncesi) "_cevirmen_olum" alanında verilmeli. Yayınevi çevirileri kullanılmaz.')


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    yol = sys.argv[1]
    P = json.load(open(yol, encoding='utf-8'))
    M = json.load(open(os.path.join(KOK, 'mevcut.json'), encoding='utf-8'))
    if not re.match(r'^\d{4}-\d{2}-\d{2}[a-z0-9-]*\.json$', os.path.basename(yol)):
        hata('Dosya adı YYYY-AA-GG.json biçiminde olmalı.')

    var_yazi = {y['slug'] for y in M['yazilar']} | {slug(y['baslik']) for y in M['yazilar']}
    for i, y in enumerate(P.get('yazilar', [])):
        ad = f'Yazı {i + 1} ({y.get("title", "?")})'
        if not y.get('title') or len(y['title']) > 70: hata(f'{ad}: başlık boş ya da 70 karakterden uzun.')
        if y.get('slug') != slug(y.get('slug') or y.get('title', '')): hata(f'{ad}: slug yalnız küçük harf, rakam ve tire içermeli.')
        if y.get('slug') in var_yazi or slug(y.get('title', '')) in var_yazi: hata(f'{ad}: bu yazı sitede zaten var.')
        if not 110 <= len(y.get('excerpt', '')) <= 160: hata(f'{ad}: excerpt (meta açıklama) 110–160 karakter olmalı ({len(y.get("excerpt", ""))}).')
        b = y.get('body', '')
        if kelime_say(b) < 900: hata(f'{ad}: gövde en az 900 kelime olmalı ({kelime_say(b)}).')
        if b.count('<h2>') < 3: hata(f'{ad}: en az 3 ara başlık (<h2>) olmalı.')
        m = re.search(r'<h2>Sık sorulan sorular</h2>(.*)$', b, re.S)
        if not m or len(re.findall(r'<h3>.*?</h3>\s*<p>.*?</p>', m.group(1), re.S)) < 3:
            hata(f'{ad}: sonda "<h2>Sık sorulan sorular</h2>" ve altında en az 3 adet <h3>soru</h3><p>cevap</p> olmalı.')
        if '<h1' in b or '<script' in b or 'style=' in b: hata(f'{ad}: gövdede h1, script ya da style olamaz.')
        if not re.search(r'href="(?:/)?[a-z0-9-]+\.html', b): hata(f'{ad}: en az bir site içi bağlantı (ör. diksiyon.html, siir-bul.html) olmalı.')
        k = y.get('kapak', '')
        if k != f'gorsel/{y.get("slug")}.jpg' or not os.path.isfile(os.path.join(KOK, k)): hata(f'{ad}: kapak gorsel/{y.get("slug")}.jpg olmalı ve dosya bulunmalı (araclar/kapak.py).')

    var_t = set(M.get('tirat_adresleri', [])) | {slug(x.split(' | ')[0] + ' ' + (x.split(' | ')[1] if ' | ' in x else '')) for x in M['tiratlar']}
    for i, d in enumerate(P.get('tiratlar', [])):
        ad = f'Tirat {i + 1} ({d.get("ad", "?")} – {d.get("karakter", "")})'
        for k in ('ad', 'karakter', 'yazar', 'kaynak', 'baglam', 'ipucu', 'metin'):
            if not (d.get(k) or '').strip(): hata(f'{ad}: "{k}" boş olamaz.')
        sec(d, 'donem', TIRAT_DONEM, ad); sec(d, 'cinsiyet', ['Kadın', 'Erkek'], ad); sec(d, 'ton', ['Dramatik', 'Trajik', 'Komik', 'Lirik'], ad); sec(d, 'sure', ['Kısa', 'Orta', 'Uzun'], ad)
        a = slug(d.get('ad', '')); kr = slug(d.get('karakter', ''))
        if a in var_t or f'{a}-{kr}' in var_t or slug(d.get('ad', '') + ' ' + d.get('karakter', '')) in var_t: hata(f'{ad}: bu tirat sitede zaten var.')
        if not 60 <= kelime_say(d.get('metin')) <= 700: hata(f'{ad}: tirat metni 60–700 kelime olmalı ({kelime_say(d.get("metin"))}).')
        telif(d, ad)

    var_s = {slug(x.replace(' | ', ' ')) for x in M['siirler']}
    for i, d in enumerate(P.get('siirler', [])):
        ad = f'Şiir {i + 1} ({d.get("ad", "?")} – {d.get("sair", "")})'
        for k in ('ad', 'sair', 'yil', 'kaynak', 'ipucu', 'metin'):
            if not (d.get(k) or '').strip(): hata(f'{ad}: "{k}" boş olamaz.')
        sec(d, 'donem', SIIR_DONEM, ad); sec(d, 'tema', SIIR_TEMA, ad); sec(d, 'ton', SIIR_TON, ad); sec(d, 'sure', ['Kısa', 'Orta', 'Uzun'], ad); sec(d, 'bicim', SIIR_BICIM, ad)
        if d.get('telif') != 'Tam metin (telifsiz)': hata(f'{ad}: yalnız telifsiz tam metinler eklenir ("telif": "Tam metin (telifsiz)").')
        if slug(d.get('ad', '') + ' ' + d.get('sair', '')) in var_s: hata(f'{ad}: bu şiir sitede zaten var.')
        if '<' in (d.get('metin') or ''): hata(f'{ad}: şiir metni düz yazı olmalı (her dize ayrı satır, kıtalar arası boş satır).')
        telif(d, ad)

    var_k = {slug(x) for x in M['kelimeler']}
    gorulen = set()
    for i, d in enumerate(P.get('kelimeler', [])):
        ad = f'Kelime {i + 1} ({d.get("k", "?")})'
        for k in ('k', 'h', 'a', 'o', 'hikaye', 'd', 'kaynak'):
            if not str(d.get(k) or '').strip(): hata(f'{ad}: "{k}" boş olamaz.')
        sec(d, 't', TUR, ad); sec(d, 'koken_dil', KELIME_DIL, ad); sec(d, 'tema', KELIME_TEMA, ad)
        if slug(d.get('k', '')) in var_k or slug(d.get('k', '')) in gorulen: hata(f'{ad}: bu kelime sitede ya da pakette zaten var.')
        gorulen.add(slug(d.get('k', '')))
        if not isinstance(d.get('zincir'), list) or len(d['zincir']) < 2: hata(f'{ad}: "zincir" en az 2 adımlı köken yolculuğu olmalı ([["dil/dönem", "biçim ve anlam"], …]).')
        if kelime_say(d.get('hikaye')) < 90: hata(f'{ad}: hikâye en az 90 kelime olmalı ({kelime_say(d.get("hikaye"))}).')
        if not re.search(r'Nişanyan|TDK|Clauson|Eyuboğlu|Räsänen|Tietze|Doerfer|Redhouse|Kubbealtı|Steingass|Lane|Etymonline|Wiktionary|Erdal|Gülensoy', d.get('kaynak', '')):
            uyari(f'{ad}: kaynakta bilinen bir sözlük adı görünmüyor; kökeni doğrulanmış kaynakla belirtin.')
        if d.get('video'): hata(f'{ad}: "video" alanı boş bırakılmalı (Instagram videoları yalnız atölye tarafından eklenir).')

    P_say = {k: len(P.get(k, [])) for k in ('yazilar', 'tiratlar', 'siirler', 'kelimeler')}
    print('Paket:', P_say)
    for u in U: print('UYARI:', u)
    for h in H: print('HATA:', h)
    if H:
        print(f'\n{len(H)} hata var. Paket gönderilemez.'); sys.exit(1)
    if '--kaydet' in sys.argv:
        M['yazilar'] += [{'slug': y['slug'], 'baslik': y['title']} for y in P.get('yazilar', [])]
        M['tiratlar'] = sorted(set(M['tiratlar']) | {' | '.join(x for x in (d['ad'], d['karakter'], d['yazar']) if x) for d in P.get('tiratlar', [])})
        M['siirler'] = sorted(set(M['siirler']) | {d['ad'] + ' | ' + d['sair'] for d in P.get('siirler', [])})
        M['kelimeler'] = sorted(set(M['kelimeler']) | {d['k'] for d in P.get('kelimeler', [])})
        json.dump(M, open(os.path.join(KOK, 'mevcut.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('mevcut.json güncellendi.')
    print('Tamam: paket gönderilebilir.')


if __name__ == '__main__':
    main()
