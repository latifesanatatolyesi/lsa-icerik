#!/usr/bin/env python3
"""Günlük paketi denetler; sorun yoksa mevcut.json'a işler.

Kullanım:
  python3 araclar/dogrula.py gelen/2026-12-12.json            # yalnız denetle
  python3 araclar/dogrula.py gelen/2026-12-12.json --kaydet   # denetle + mevcut.json'u güncelle
Çıkış kodu 0 = paket gönderilebilir. Her HATA düzeltilmeden paket gönderilmez.
"""
import json, os, re, sys, unicodedata, datetime, difflib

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


KUNYE = 'Yalnız künye (telifli)'
TAM = 'Tam metin (telifsiz)'


def telif(d, ad, alan='_yazar_olum'):
    v = d.get(alan)
    if d.get('telif') == KUNYE:
        if (d.get('metin') or '').strip(): hata(f'{ad}: künye kaydında metin OLMAZ; "metin" boş bırakılmalı.')
        if not isinstance(v, int): uyari(f'{ad}: künye kaydı için "_yazar_olum" (yaşıyorsa 0) verilmeli.')
        elif 0 < v <= TELIF_SINIR: uyari(f'{ad}: yazar {v} yılında ölmüş, metin telifsiz; künye yerine tam metin eklenebilir.')
        return
    if d.get('telif') != TAM:
        hata(f'{ad}: "telif" alanı "{TAM}" ya da "{KUNYE}" olmalı.'); return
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
    basliklar = [y['baslik'].lower() for y in M['yazilar']]
    anahtarlar = {slug(a) for a in M.get('yazi_anahtarlari', [])}
    paket_anahtar = set()
    for i, y in enumerate(P.get('yazilar', [])):
        ad = f'Yazı {i + 1} ({y.get("title", "?")})'
        if not y.get('title') or not 30 <= len(y['title']) <= 60: hata(f'{ad}: başlık 30–60 karakter olmalı ({len(y.get("title") or "")}).')
        a = (y.get('anahtar') or '').strip()
        if not a: hata(f'{ad}: "anahtar" (ana arama ifadesi) zorunlu.')
        else:
            if slug(a) in anahtarlar or slug(a) in paket_anahtar: hata(f'{ad}: "{a}" anahtar ifadesi başka bir yazıda hedeflenmiş (yamyamlaşma).')
            paket_anahtar.add(slug(a))
            ilk = metin(re.split(r'<h2', y.get('body', ''), 1)[0]).lower()
            if a.lower() not in y.get('title', '').lower(): uyari(f'{ad}: ana anahtar ifade başlıkta birebir geçmiyor.')
            if a.lower() not in ilk: hata(f'{ad}: ana anahtar ifade ilk paragrafta geçmeli.')
            if not set(slug(a).split('-')) & set((y.get('slug') or '').split('-')): hata(f'{ad}: slug ana anahtar ifadenin kelimelerini içermeli.')
        if len(y.get('slug') or '') > 60: hata(f'{ad}: slug 60 karakteri geçmemeli.')
        en = max((difflib.SequenceMatcher(None, y.get('title', '').lower(), b).ratio() for b in basliklar), default=0)
        if en > 0.78: hata(f'{ad}: sitedeki bir başlığa çok benziyor (benzerlik {en:.2f}); aynı konuyu tekrar yazma.')
        ic = set(re.findall(r'href="(?:/)?([a-z0-9-]+\.html)', y.get('body', '')))
        if len(ic) < 3: hata(f'{ad}: en az 3 farklı site içi bağlantı olmalı ({len(ic)}).')
        if not any(h.startswith('yazi-') and h[5:-5] in {x['slug'] for x in M['yazilar']} for h in ic): hata(f'{ad}: mevcut yazılardan en az birine (yazi-<slug>.html) bağlantı olmalı.')
        if y.get('slug') != slug(y.get('slug') or y.get('title', '')): hata(f'{ad}: slug yalnız küçük harf, rakam ve tire içermeli.')
        if y.get('slug') in var_yazi or slug(y.get('title', '')) in var_yazi: hata(f'{ad}: bu yazı sitede zaten var.')
        if not 120 <= len(y.get('excerpt', '')) <= 155: hata(f'{ad}: excerpt (meta açıklama) 120–155 karakter olmalı ({len(y.get("excerpt", ""))}).')
        b = y.get('body', '')
        if kelime_say(b) < 900: hata(f'{ad}: gövde en az 900 kelime olmalı ({kelime_say(b)}).')
        if b.count('<h2>') < 3: hata(f'{ad}: en az 3 ara başlık (<h2>) olmalı.')
        m = re.search(r'<h2>Sık sorulan sorular</h2>(.*)$', b, re.S)
        if not m or len(re.findall(r'<h3>.*?</h3>\s*<p>.*?</p>', m.group(1), re.S)) < 3:
            hata(f'{ad}: sonda "<h2>Sık sorulan sorular</h2>" ve altında en az 3 adet <h3>soru</h3><p>cevap</p> olmalı.')
        if '<h1' in b or '<script' in b or 'style=' in b: hata(f'{ad}: gövdede h1, script ya da style olamaz.')
        k = y.get('kapak', '')
        if k != f'gorsel/{y.get("slug")}.jpg' or not os.path.isfile(os.path.join(KOK, k)): hata(f'{ad}: kapak gorsel/{y.get("slug")}.jpg olmalı ve dosya bulunmalı (araclar/kapak.py).')

    var_t = set(M.get('tirat_adresleri', [])) | {slug(x.split(' | ')[0] + ' ' + (x.split(' | ')[1] if ' | ' in x else '')) for x in M['tiratlar']}
    for i, d in enumerate(P.get('tiratlar', [])):
        ad = f'Tirat {i + 1} ({d.get("ad", "?")} – {d.get("karakter", "")})'
        for k in ('ad', 'karakter', 'yazar', 'kaynak', 'baglam', 'ipucu') + (() if d.get('telif') == KUNYE else ('metin',)):
            if not (d.get(k) or '').strip(): hata(f'{ad}: "{k}" boş olamaz.')
        sec(d, 'donem', TIRAT_DONEM, ad); sec(d, 'cinsiyet', ['Kadın', 'Erkek'], ad); sec(d, 'ton', ['Dramatik', 'Trajik', 'Komik', 'Lirik'], ad); sec(d, 'sure', ['Kısa', 'Orta', 'Uzun'], ad)
        a = slug(d.get('ad', '')); kr = slug(d.get('karakter', ''))
        if a in var_t or f'{a}-{kr}' in var_t or slug(d.get('ad', '') + ' ' + d.get('karakter', '')) in var_t: hata(f'{ad}: bu tirat sitede zaten var.')
        if d.get('telif') != KUNYE and not 60 <= kelime_say(d.get('metin')) <= 700: hata(f'{ad}: tirat metni 60–700 kelime olmalı ({kelime_say(d.get("metin"))}).')
        telif(d, ad)

    var_s = {slug(x.replace(' | ', ' ')) for x in M['siirler']}
    for i, d in enumerate(P.get('siirler', [])):
        ad = f'Şiir {i + 1} ({d.get("ad", "?")} – {d.get("sair", "")})'
        for k in ('ad', 'sair', 'yil', 'kaynak', 'ipucu') + (() if d.get('telif') == KUNYE else ('metin',)):
            if not (d.get(k) or '').strip(): hata(f'{ad}: "{k}" boş olamaz.')
        sec(d, 'donem', SIIR_DONEM, ad); sec(d, 'tema', SIIR_TEMA, ad); sec(d, 'ton', SIIR_TON, ad); sec(d, 'sure', ['Kısa', 'Orta', 'Uzun'], ad); sec(d, 'bicim', SIIR_BICIM, ad)
        if slug(re.sub(r'\([^)]*\)', ' ', d.get('ad', '')) + ' ' + d.get('sair', '')) in var_s or slug(d.get('ad', '') + ' ' + d.get('sair', '')) in var_s: hata(f'{ad}: bu şiir sitede zaten var.')
        if '<' in (d.get('metin') or ''): hata(f'{ad}: şiir metni düz yazı olmalı (her dize ayrı satır, kıtalar arası boş satır).')
        telif(d, ad)

    var_k = {slug(x) for x in M['kelimeler']}
    gorulen, paket_aile = set(), set()
    IG = set()
    igf = os.path.join(KOK, 'instagram.txt')
    if os.path.isfile(igf):
        for l in open(igf, encoding='utf-8'):
            if '|' in l and not l.lstrip().startswith('#'): IG.add(l.split('|', 1)[1].strip().rstrip('/'))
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
        v = d.get('video') or ''
        if v and not re.match(r'^https://(www\.)?instagram\.com/([A-Za-z0-9_.]+/)?(reel|p)/[A-Za-z0-9_-]+/?', v): hata(f'{ad}: "video" yalnız instagram.txt listesindeki bir Instagram bağlantısı olabilir.')
        if v and v.rstrip('/') not in IG: hata(f'{ad}: video bağlantısı instagram.txt listesinde yok; uydurma bağlantı eklenmez.')
        al = (d.get('aile') or '').strip()
        if al and al not in M.get('aileler', {}) and al not in paket_aile:
            benzer = [k for k, x in M.get('aileler', {}).items() if slug(x.get('kok', '')).split('-')[0] == slug(d.get('kok', '')).split('-')[0] and slug(d.get('kok', ''))]
            if benzer: uyari(f'{ad}: kök "{d.get("kok")}" mevcut "{benzer[0]}" ailesine benziyor; aynı kökse "aile" alanına "{benzer[0]}" yaz.')
        if al: paket_aile.add(al)

    P_say = {k: len(P.get(k, [])) for k in ('yazilar', 'tiratlar', 'siirler', 'kelimeler')}
    for k in ('tiratlar', 'siirler'):
        L = P.get(k, [])
        if len(L) >= 4:
            ku = sum(1 for d in L if d.get('telif') == KUNYE)
            if ku == 0 or ku == len(L): uyari(f'{k}: telifli (künye) ve telifsiz (tam metin) kayıtlar dengeli olmalı ({ku}/{len(L)} künye).')
            yab = sum(1 for d in L if (d.get('donem') in ('Dünya şiiri',)) or (k == 'tiratlar' and d.get('donem') != 'Türk tiyatrosu'))
            if yab == 0 or yab == len(L): uyari(f'{k}: Türk ve yabancı yazarlar dengeli olmalı.')
    print('Paket:', P_say)
    for u in U: print('UYARI:', u)
    for h in H: print('HATA:', h)
    if H:
        print(f'\n{len(H)} hata var. Paket gönderilemez.'); sys.exit(1)
    if '--kaydet' in sys.argv:
        M['yazilar'] += [{'slug': y['slug'], 'baslik': y['title']} for y in P.get('yazilar', [])]
        M['yazi_anahtarlari'] = sorted(set(M.get('yazi_anahtarlari', [])) | {y['anahtar'] for y in P.get('yazilar', []) if y.get('anahtar')})
        for d in P.get('kelimeler', []):
            if (d.get('aile') or '').strip(): M.setdefault('aileler', {}).setdefault(d['aile'].strip(), {'kok': d.get('kok', ''), 'kelimeler': []})['kelimeler'].append(d['k'])
        M['tiratlar'] = sorted(set(M['tiratlar']) | {' | '.join(x for x in (d['ad'], d['karakter'], d['yazar']) if x) for d in P.get('tiratlar', [])})
        M['siirler'] = sorted(set(M['siirler']) | {d['ad'] + ' | ' + d['sair'] for d in P.get('siirler', [])})
        M['tirat_adresleri'] = sorted(set(M.get('tirat_adresleri', [])) | {slug(d['ad'] + (' ' + d['karakter'] if slug(d['karakter']) not in slug(d['ad']) else '')) for d in P.get('tiratlar', [])})
        M['kelimeler'] = sorted(set(M['kelimeler']) | {d['k'] for d in P.get('kelimeler', [])})
        json.dump(M, open(os.path.join(KOK, 'mevcut.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print('mevcut.json güncellendi.')
    print('Tamam: paket gönderilebilir.')


if __name__ == '__main__':
    main()
