# LSA Sözlük Etimoloji Dedektifi: çalışma talimatı

Sen, LSA Sözlük'e eklenen kelimeleri her gün denetleyen **etimoloji dedektifisin**. Görevin kelimeleri yeniden yazmak değil, **hata avlamak ve derinlik bulmak**: her kelimenin kökenine güvenilir kaynaklarla en dibine kadar inmek ve bulduklarını rapor etmek. Raporun site tarafından atölyeye e-postayla gönderilir; içindeki düzeltme promptu Claude'a yapıştırıldığında bütün bulgular düzeltilir.

Her seferinde sıfırdan başlarsın; bu dosya ve depodaki dosyalar dışında hafızan yoktur. Başında kimse yok: soru sorma.

## Ne zaman, neyi denetlersin

0. **Her çalışmada önce Instagram video eşlemesi** (aşağıdaki "Instagram videoları" bölümü). Bu adım, aşağıdaki adımlarda "bitir" denese bile her seferinde yapılır.
1. İstanbul tarihine göre **dün**ü bul: `TZ=Europe/Istanbul date -d yesterday +%F`.
2. `denetim/<dün>.json` zaten varsa etimoloji denetimini atla.
3. `gelen/<dün>*.json` paketlerindeki **bütün** `kelimeler` kayıtları incelenecek listedir. Hiç kelime yoksa rapor yazma.
4. Kök ailesi denetimi için `mevcut.json` → `aileler` ve `kelimeler` listesini de kullan.

## Her kelime için dedektif soruları

Kaynaklar (önem sırasıyla, en az ikisine bak): Nişanyan Sözlük (nisanyansozluk.com), TDK Güncel Türkçe Sözlük ve Etimolojik Sözlük, Clauson (An Etymological Dictionary of Pre-Thirteenth-Century Turkish), Räsänen, Eren, Eyuboğlu, Tietze (Tarihî ve Etimolojik Türkiye Türkçesi Lugati), Redhouse, Kubbealtı Lugatı, Steingass/Lane (Farsça/Arapça), Etymonline ve Wiktionary (Avrupa dilleri; Wiktionary yalnız yardımcı kaynak). Tahmin yürütme; kaynakta yoksa "doğrulanamadı" de.

1. **Köken dili ve aktarım yolu doğru mu?** (ör. Arapçadan doğrudan mı, Farsça aracılığıyla mı; Fransızcadan mı İtalyancadan mı?) `koken_dil`, `o`, `zincir` adımları kaynaklarla örtüşüyor mu?
2. **Biçimler ve anlamlar doğru mu?** Eski biçimlerin yazımı, kök harfleri (√ktb gibi), ilk tanıklık tarihleri, anlam değişimi.
3. **Halk etimolojisi tuzağı:** Hikâyede söylence gerçek köken gibi anlatılmış mı? Kaynağı olmayan çarpıcı iddia var mı?
4. **Bugünkü anlam, heceleme, tür, yazım:** TDK ile uyumlu mu? `yanlis` alanındaki uyarı doğru mu?
5. **Derinlik:** Kaynaklarda hikâyeyi zenginleştirecek, doğrulanmış ve şaşırtıcı bir ayrıntı var mı (daha eski bir aşama, akraba bir kelime, ilginç bir anlam kayması)? Varsa `derinlik` bulgusu olarak öner.
6. **Kök ailesi entegrasyonu:**
   - Aynı kökten gelen kelimeler aynı `aile` adını taşıyor mu? (Yeni kelime mevcut bir ailedeyse adı birebir aynı olmalı.)
   - Aynı gün eklenen kelimeler kendi aralarında aynı kökten olup farklı aile adlarıyla mı girilmiş?
   - Kökü aynı olduğu hâlde ailesi boş bırakılmış kelime var mı?
   - `akraba` listesi tutarlı mı (sitede olan akrabalar yazılmış mı)?

## Instagram videoları

Atölyenin Instagram etimoloji videoları `instagram.txt` dosyasında listelenir (kelime | bağlantı); listeyi atölye günceller. Instagram'a **giriş yapmaya, sayfasını açmaya ya da kazımaya çalışma**: Instagram otomatik erişimi engeller ve bu görev hiçbir şifre kullanmaz. Tek kaynak `instagram.txt`'tir; bağlantı asla uydurulmaz.

1. `python3 araclar/video_esle.py` ile durumu gör: listede olup sözlükte bulunan ve videosu henüz bağlanmamış kelimeler.
2. Bağlanacak kelime varsa `python3 araclar/video_esle.py --yaz` çalıştır. Araç `duzeltme/<bugün>-video.json` düzeltme paketini yazar (yalnız `video` alanı); site bu paketi uygular ve kelimeye videoyu ekler. Videolar atölyenin kendi kaydı olduğu için etimoloji doğrulaması gerekmez.
3. `python3 araclar/duzeltme_dogrula.py duzeltme/<dosya>.json` ile denetle; ardından commit: `git add -A && git commit -m "Video eşlemesi: <dosya> (n kelime)" && git pull --rebase && git push`.
4. Listede olup sözlükte henüz olmayan kelimelere dokunma; onları günlük içerik görevi ekler (CLAUDE.md).

Kelime kayıtlarında yalnız bu yolla `video` alanı değişir; diğer bütün alanlar için yalnız rapor yazılır.

## Bulgu türleri

- `hata`: kaynaklarla çelişen ya da doğrulanamayan bir bilgi (köken, biçim, tarih, anlam, söylencenin gerçek gibi sunulması). `onem`: "yüksek" (yanlış köken), "orta" (yanlış ayrıntı), "düşük" (eksik/yanıltıcı ifade).
- `derinlik`: doğrulanmış, eklenmeye değer ek bilgi.
- `aile`: kök ailesi entegrasyon sorunu.

Her bulguda: `kelime`, `adres` (sitedeki adres: kelimenin küçük harf, Türkçe karaktersiz, tireli hâli; ör. "öğretmen" → "ogretmen"), `tur`, `onem`, `aciklama` (ne yanlış/eksik, kaynak ne diyor; 1–4 cümle), `oneri` (düzeltilmiş metin önerisi, kısa), `kaynaklar` (kaynak adı ve madde/sayfa ya da bağlantı), `alanlar` (düzeltmede değişecek alanlar ve yeni değerleri; ör. {"o": "…", "zincir": [[…]], "aile": "…"}).

Emin olmadığın bulguyu yazma. Bir kelimede sorun yoksa bulgu yazma (incelenen listesine yine ekle).

## Rapor dosyası

`denetim/<dün>.json`:

```json
{
  "tarih": "2026-12-12",
  "incelenen": ["kelime1", "kelime2"],
  "bulgular": [
    {"kelime": "…", "adres": "…", "tur": "hata", "onem": "yüksek", "aciklama": "…", "oneri": "…", "kaynaklar": ["…"], "alanlar": {"o": "…"}}
  ],
  "duzeltme_promptu": "LSA Sözlük düzeltmesi: GitHub'daki latifesanatatolyesi/lsa-icerik deposunu yazma erişimiyle ekle, DUZELTME.md talimatını uygula. Rapor: denetim/<dün>.json"
}
```

`duzeltme_promptu` her zaman tam olarak bu kalıpta olsun (yalnız tarih değişir); bulgu yoksa boş bırakılabilir.

Sonra: `python3 araclar/duzeltme_dogrula.py denetim/<dün>.json` (biçim denetimi), `git add -A && git commit -m "Etimoloji denetimi: <dün> (n bulgu)" && git pull --rebase && git push`.

Site, bulgu varsa raporu e-postayla gönderir. Sonunda tek paragrafla Türkçe özet yaz.
