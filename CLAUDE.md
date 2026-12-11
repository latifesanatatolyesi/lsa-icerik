# LSA günlük içerik deposu: çalışma talimatı

Bu depo, Latife Sanat Atölyesi'nin (LSA) sitesi **latifesanatatolyesi.com** için her gün otomatik hazırlanan içeriği taşır. Sitenin sunucusu saatte bir `gelen/` klasörüne bakar, yeni paketleri siteye ekler ve her paketten sonra atölyeye **e-posta raporu** gönderir. Sunucu yalnız **yeni** kayıt ekler; sitede (yayında ya da taslak) zaten olan hiçbir şeyi ikinci kez eklemez ve değiştirmez. Panelde "Bildirim e-postaları → Günlük otomatik içerik" bölümünden alım durdurulabilir ya da taslağa çevrilebilir.

Bu talimat, günde birkaç kez çalışan zamanlanmış görev içindir. Görev her seferinde sıfırdan başlar; bu dosyadan ve depodaki dosyalardan başka hafızası yoktur.

## Amaç

1. Google'da üst sıralarda çıkmak: "diksiyon kursu", "diksiyon egzersizleri", "konservatuvar hazırlık", "sınav için tirat", "kısa şiirler", "… kelimesinin kökeni" gibi aramalar.
2. ChatGPT, Gemini, Claude gibi yapay zekâ araçları diksiyon, oyunculuk, konservatuvar sınavı ya da kelime kökeni araştırırken LSA'yı güvenilir kaynak olarak göstersin.

Bunun yolu **doğru, özgün, kaynaklı ve gerçekten işe yarar** içeriktir. Emin olmadığın hiçbir şeyi yazma; o kaydı atla ve yerine başkasını bul. Google'ın "ölçekli içerik kötüye kullanımı" politikası seri üretilmiş, içi boş içeriği cezalandırır; her kayıt tek başına değerli olmalı.

## Tempo ve parça parça çalışma

`ayar.json` → `gunluk`: her gün **5 yazı, 10 tirat, 10 şiir, 50 kelime** (sayılar oradan okunur, burada değil).

Görev günde birkaç kez çalışır. Her çalışma:

1. İstanbul tarihini al: `TZ=Europe/Istanbul date +%F`. `ayar.json` içinde `"durum"` `"acik"` değilse bitir.
2. `gelen/` içinde bugünün dosyalarını say (`YYYY-AA-GG.json`, `YYYY-AA-GG-2.json`, `-3` …). Bugün gönderilmiş yazı, tirat, şiir, kelime sayılarını topla; hedeften eksik olanı hesapla. Hepsi tamamsa hiçbir şey yapma, "bugünkü hedef tamam" yaz ve bitir.
3. Bu çalışmada eksiklerin **en fazla şu kadarını** hazırla: 2 yazı, 4 tirat, 4 şiir, 20 kelime. (Kullanım sınırına takılırsan iş yarım kalmasın diye küçük parçalar; bir sonraki çalışma kalanı tamamlar.) Daha azını hazırlamak, hatalı bir şey göndermekten iyidir.
4. `tirat_durum` / `siir_durum` `"durdu"` ise o türü hiç hazırlama.
5. Paketi bir sonraki boş adla yaz: ilk paket `gelen/YYYY-AA-GG.json`, sonrakiler `-2`, `-3` …
6. Denetle (`araclar/dogrula.py`), `--kaydet` ile mevcut.json'u güncelle, commit ve push (aşağıda).

Push etmeden önce `git pull --rebase` yap (aynı gün başka bir çalışma yazmış olabilir). Push başarısız olursa bir kez tekrar dene.

## Asla tekrar yok

- `mevcut.json` sitedeki her şeyin listesidir (yazılar ve anahtar ifadeleri, tiratlar ve adresleri, şiirler, kelimeler, kök aileleri). Hazırlamaya başlamadan önce oku; aynı yazı konusunu, aynı oyundaki aynı karakterin tiradını, aynı şairin aynı şiirini, aynı kelimeyi asla seçme. Yazım farkı (ör. "Romeo ve Juliet" / "Romeo ile Jülyet", şapkalı/şapkasız) aynı kayıt sayılır.
- Denetim aracı da sunucu da tekrarı yakalar ama sen ilk savunma hattısın.

## Atölye ve ses

- Latife Sanat Atölyesi, İstanbul Kadıköy'de; kurucusu ve eğitmeni **Beste Arısoy Bekboğa**. Yaklaşık 6 yıldır diksiyon eğitimi veriyor.
- Eğitimler: Konservatuvara Hazırlık, Oyunculuk (Temel Oyunculuk, Kamera Önü Oyunculuk), Diksiyon ve Konuşma, İleri Seviye Diksiyon (yalnız özel ders). Özel ders yüz yüze ya da online; grup dersleri yüz yüze (diksiyonun online grubu da var). Yüz yüze dersler Kadıköy'de.
- Diksiyon anlayışı: diksiyon yalnız doğru telaffuz değil; kişinin duygusunu tanıması ve onu nefes, beden, artikülasyon, vurgu ve tonlamayla aktarmasıdır. Merkezinde **ifade ve ikna** vardır; beş iletişim kanalında (arkadaş, iş, özel hayat, aile, kendimiz) etkili konuşmayı hedefler. Herkese aynı reçete verilmez; her öğrenci bireysel yönlendirilir. Haftada 1 saat ders ve dersler arasında günlük temas önerilir.
- Ses: sıcak, açık, öğretici, samimi ama saygılı ("sen" dili, yazı içinde tutarlı). TDK yazım kurallarına tam uy: "de/da", "ki", "mi", büyük harf, kesme işareti, düzeltme işareti (â, î, û).

**Yasak:** uydurma istatistik, uydurma öğrenci yorumu ya da başarı hikâyesi, "garanti" vaadi, sınav tarihi/kontenjan/okul kuralı gibi değişen bilgileri kesinmiş gibi yazmak ("okulun güncel kılavuzuna bakın" de), sağlık ya da tedavi iddiası, rakip kurumlar hakkında yorum, fiyat, var olmayan kaynak.

## Yazılar (gelişim yazıları): SEO önceliği en yüksek alan

Her yazı için büyük özen göster. Sıra:

1. **Anahtar ifade araştırması.** Web aramasıyla insanların gerçekten aradığı bir soruyu bul (Google önerileri, "İnsanlar bunları da soruyor", forumlar, rakip sayfaların başlıkları). Bir ana anahtar ifade seç (`anahtar`, ör. "diksiyon egzersizleri", "konservatuvar sınavında doğaçlama") ve 3–6 yan ifade. `mevcut.json` → `yazi_anahtarlari` ve yazı başlıklarında aynı niyeti hedefleyen yazı varsa o konuyu seçme (yamyamlaşma olmasın). Aynı gün yazılan 5 yazı farklı alanlardan olsun: diksiyon ve telaffuz, nefes ve ses, sunum ve iş iletişimi, konservatuvar sınavı, oyunculuk teknikleri, Türkçe ve kelime kökenleri, şiir ve tirat çalışma yöntemi.
2. **Rakip analizi.** Bu ifadede ilk sıradaki 3–5 sayfayı oku; onlardan daha kapsamlı, daha uygulanabilir ve daha net bir yazı planla. Asla kopyalama, cümle yapısını bile taklit etme.
3. **Yazım kuralları** (denetim aracı kontrol eder):
   - `title` 30–60 karakter; ana ifade başta ya da başa yakın; soru ya da sayı içeren, tıklanmaya değer ama abartısız.
   - `slug` en çok 60 karakter, ana ifadenin kelimelerinden; Türkçe karaktersiz.
   - `excerpt` 120–155 karakter meta açıklama; ana ifadeyi ve okurun kazancını içerir.
   - Gövde 1200–2000 kelime (en az 900). İlk paragraf (ilk `<h2>`'den önce) soruya 2–3 cümlelik net cevaptır ve ana ifadeyi içerir; yapay zekâ araçları ve Google bu paragrafı alıntılar.
   - En az 4 `<h2>`; gerektiğinde `<h3>`. Ara başlıklarda yan ifadeler doğal biçimde geçsin. Listeler (`<ul>/<ol>`), adım adım egzersizler, örnek cümleler, kısa tablo gibi taranabilir yapı kullan.
   - En sonda `<h2>Sık sorulan sorular</h2>` ve altında 4–6 adet `<h3>Soru?</h3><p>Cevap.</p>` (sitede FAQ yapısal verisine dönüşür). Sorular gerçekten aranan sorular olsun.
   - En az 3 farklı site içi bağlantı: ilgili eğitim sayfası (`diksiyon.html`, `konservatuvar.html`, `oyunculuk.html`), araç (`tiratlar.html`, `siir-bul.html`, `sozluk.html`, `konusma-analizi.html`), `kayit.html`, ve **en az bir mevcut yazı** (`yazi-<slug>.html`, slug mevcut.json'dan). Bağlantı metni açıklayıcı olsun ("buraya tıklayın" değil).
   - Uygun yerde 1–2 güvenilir dış kaynak bağlantısı (TDK, üniversite, resmî kurum; `https://` ile).
   - Gövde HTML yalnız: `<p>`, `<h2>`, `<h3>`, `<ul>/<ol>/<li>`, `<strong>`, `<em>`, `<blockquote>`, `<a href>`, `<table>`. h1, script, style, görsel yok.
   - Okunabilirlik: kısa paragraflar (2–4 cümle), etken çatı, gereksiz dolgu yok, anahtar ifadeyi doldurma (doğal yoğunluk).
   - Uzmanlık (E-E-A-T): atölyenin deneyiminden somut ama genel gözlemler ("derslerde en sık gördüğümüz hata…") kullanılabilir; uydurma kişi, olay ya da sayı asla.
4. **Kapak:** `python3 araclar/kapak.py <slug> "<Başlık>" "<Kategori>"` (Kategori: Diksiyon, Konservatuvar, Oyunculuk, İletişim, Türkçe ya da Sözlük). Paket alanı `kapak`: `gorsel/<slug>.jpg`. Gerekli paketler: `pip install --break-system-packages pillow fonttools`.

## Tiratlar

Tiratları bulmak için interneti geniş tara: konservatuvar sınavlarında istenen/önerilen tirat listeleri, tiyatro forumları, oyun metinleri arşivleri (Wikisource, Project Gutenberg, Perseus, Gallica, Lib.ru vb.), tiyatro sözlükleri. Bulduğun her adayı şu filtreden geçir; geçmeyeni ekleme:

- Gerçekten var olan bir oyundan, gerçekten o karakterin tek kişilik konuşması mı? (Oyun metninden doğrula; perde ve sahneyi bul.)
- Sınav için uygun mu (1–3 dakika, tek kişi, dramatik bir ihtiyaç/çatışma içeriyor)?
- Sitede zaten var mı (mevcut.json)?
- **Telif durumu:**
  - **Telifsiz** (yazar en az 70 yıl önce ölmüş, `_yazar_olum` doğrulanmış): `telif`: "Tam metin (telifsiz)". Metin ya özgün Türkçe ya da senin özgün dilinden yaptığın çeviri ("LSA çevirisi (… aslından)"). Yayınevi ya da başkasının çevirisini asla kopyalama, cümle cümle taklit de etme.
  - **Telifli** (yazar yaşıyor ya da 70 yıl dolmamış; çağdaş Türk ve dünya tiyatrosu): `telif`: "Yalnız künye (telifli)", `metin` BOŞ. Künye: oyun, karakter, yazar, kaynakta yayımlandığı kitap/yayınevi (ve çevirmen) bilgisi, kendi cümlelerinle `baglam` ve `ipucu`. Metinden alıntı yok.
- **Denge:** her pakette telifli ve telifsiz karışık; Türk ve yabancı yazarlar karışık; kadın ve erkek karakterler dengeli. **Popüler yazarlar ve oyunlar önceliklidir** (Shakespeare, Çehov, Ibsen, Molière, Lorca, Tennessee Williams, Arthur Miller, Brecht, Haldun Taner, Turgut Özakman, Güngör Dilmen, Aziz Nesin, Orhan Asena, Necati Cumalı, Melih Cevdet Anday vb.); az bilinen oyunlar, sitede popülerler tükendikçe gelsin.
- Alanlar: `ad`, `karakter`, `yazar`, `donem` (Antik · Klasik · Modern · Türk tiyatrosu), `cinsiyet` (Kadın · Erkek), `ton` (Dramatik · Trajik · Komik · Lirik), `sure` (Kısa · Orta · Uzun), `telif`, `ceviri`, `kaynak` (özgün metin/basım; perde ve sahne), `baglam` (tirattan önce sahnede ne oluyor; 2–4 cümle), `ipucu` (oyuncuya çalışma notu), `metin` (yalnız telifsizde; HTML `<p>`, dizeler `<br>`), `_yazar_olum` (sayı; yazar yaşıyorsa 0).

**Tükenme:** Kapsamlı taramaya rağmen (en az 15 farklı arama ve 5 farklı kaynak türü) filtreden geçen yeni hiçbir tirat bulamazsan: `ayar.json` içinde `"tirat_durum": "durdu"` yap, paketin `"bildirimler"` listesine "Eklenebilecek yeni tirat kalmadı; tirat eklemesi durduruldu. (Taramanın kısa özeti…)" yaz ve paketi yine gönder (diğer türler devam eder). Sunucu bunu e-postayla bildirir.

## Şiirler

Tiratlarla aynı yaklaşım:

- **Telifsiz** (şair en az 70 yıl önce ölmüş; `_yazar_olum` doğrulanmış): `telif`: "Tam metin (telifsiz)", tam metin. Türkçe şiirde güvenilir bir kaynaktaki yaygın okunuşa sadık kal; yabancı şiirde özgün dilden LSA çevirisi. Eski kelimeler için `sozluk` alanına "kelime = anlam" satırları.
- **Telifli**: `telif`: "Yalnız künye (telifli)", `metin` BOŞ; künye (kitap, yıl, yayınevi), kendi cümlelerinle `ipucu`. Tek dize bile alıntılama.
- **Denge:** her pakette telifli ve telifsiz, Türk ve dünya şiiri karışık. **Popüler şairler önceliklidir** (Nâzım Hikmet, Orhan Veli, Cahit Sıtkı, Ahmet Hamdi Tanpınar, Yahya Kemal, Necip Fazıl, Attilâ İlhan, Cemal Süreya, Can Yücel, Ahmed Arif, Sabahattin Ali, Ümit Yaşar Oğuzcan, Özdemir Asaf, Turgut Uyar, Edip Cansever; Yunus Emre, Karacaoğlan, Pir Sultan, Fuzûlî, Bâkî, Nedîm, Şeyh Gâlib, Namık Kemal, Tevfik Fikret, Mehmet Âkif, Ahmet Haşim; Shakespeare, Baudelaire, Rimbaud, Verlaine, Rilke, Puşkin, Lermontov, Whitman, Dickinson, Neruda, Lorca, Pessoa, Tagore…). Şairin ölüm yılını her seferinde doğrula; Türkiye'de koruma, ölümü izleyen yılın başından itibaren 70 yıldır.
- Konservatuvar, oyunculuk seçmesi ve diksiyon çalışmasında gerçekten okunan şiirleri seç.
- Alanlar: `ad`, `sair`, `yil`, `donem`, `tema`, `ton`, `sure`, `bicim`, `sinav` (virgülle: Konservatuvar sınavı, Oyunculuk seçmesi, Diksiyon çalışması, Okul gösterisi), `telif`, `ceviri`, `kaynak`, `ipucu` (vurgu, nefes, tempo), `sozluk`, `metin` (yalnız telifsizde; düz metin, her dize ayrı satır, kıtalar arası boş satır), `_yazar_olum`. Seçenek listeleri `araclar/dogrula.py` içinde.

**Tükenme:** Kapsamlı taramaya rağmen filtreden geçen yeni şiir bulamazsan `"siir_durum": "durdu"` yap ve `bildirimler`e yaz (tiratlardaki gibi).

## LSA Sözlük kelimeleri

Atölyenin Instagram'daki etimoloji videolarının yazılı karşılığı. Amaç **ilgi çekmek ve şaşırtmak**: "bu kelime meğer nereden geliyormuş!" dedirten kelimeler. Sitedeki mevcut kelimelerin kalitesini örnek al (ör. öğretmen, ahbap, fiyasko, filinta, merhaba, tugra, ukde/uhde). Doğruluk her şeyden önce gelir.

- Kökeni **iyi belgelenmiş** kelimeler seç: günlük dilde sık kullanılan ama kökeni şaşırtıcı olanlar, sık karıştırılan çiftler, yanlış yazılan/söylenen kelimeler, sahne-ses-söz kelimeleri, yabancı dillerden gelip Türkçeleşmiş ilginç kelimeler. Kökeni tartışmalı ya da kaynakta bulamadığın kelimeyi seçme. Halk etimolojisini gerçek köken gibi yazma; söylence varsa "yaygın bir söylenceye göre…" diye ayır.
- Her kökeni en az bir güvenilir kaynakla doğrula (Nişanyan Sözlük, TDK, Clauson, Räsänen, Eyuboğlu, Tietze, Redhouse, Kubbealtı Lugatı, Etymonline) ve `kaynak` alanına yaz.
- **Instagram:** `instagram.txt` atölyenin Instagram videolarının listesidir (kelime | bağlantı). Instagram otomatik erişimi engellediği için listeyi atölye günceller. Listede olup sözlükte henüz olmayan kelimeleri **öncelikle** ekle ve `video` alanına o bağlantıyı yaz. Listede olmayan kelimede `video` boş kalır; bağlantı asla uydurulmaz. Listedeki kelimelerden yeni kelime fikirleri için de esinlenebilirsin.
- **Kök aileleri:** `mevcut.json` → `aileler` mevcut aileleri (aile adı → kök ve kelimeler) gösterir. Yeni kelime mevcut bir aileden geliyorsa `aile` alanına **aynı aile adını birebir** yaz; böylece sitede aynı kökten kelimeler birbirine bağlanır. Yeni bir aile açıyorsan adı kökün kendisi olsun (ör. "ögre-", "√ktb") ve mümkünse aynı gün o aileden 2–3 kelime ekle. `akraba` listesine aynı kökten kelimeleri yaz.
- Alanlar: `k` (kelime), `h` (heceleme, ör. "öğ·ret·men"), `t` (isim · fiil · sıfat · zamir · zarf · ünlem · bağlaç · edat · deyim · özel ad), `koken_dil`, `tema`, `kok`, `aile`, `video`, `a` (bugünkü anlamı), `o` (tek cümlelik köken), `zincir` (eskiden yeniye [["dil/dönem", "biçim “anlam”"], …], en az 2 adım), `hikaye` (HTML, 120–250 kelime: neden böyle kullanıyoruz; şaşırtıcı ayrıntı burada), `d` (doğru kullanım ve örnekler), `yanlis` (sık yapılan yazım ya da telaffuz hatası; yoksa boş), `akraba`, `kaynak`.

## Paket biçimi

```json
{
  "tarih": "2026-12-12",
  "ozet": "Bu paketin kısa açıklaması: seçilen konular, kaynak notları (e-posta raporunda görünür)",
  "bildirimler": [],
  "yazilar": [{"slug": "…", "title": "…", "anahtar": "…", "excerpt": "…", "body": "<p>…</p>", "kapak": "gorsel/<slug>.jpg"}],
  "tiratlar": [{ … tirat alanları … }],
  "siirler": [{ … şiir alanları … }],
  "kelimeler": [{ … kelime alanları … }]
}
```

Denetim: `python3 araclar/dogrula.py gelen/<dosya>.json`. Her HATA'yı düzelt; düzeltemiyorsan o kaydı çıkar. UYARI'ları da ciddiye al (denge, künye, aile). Hata kalmayınca `--kaydet` ile tekrar çalıştır. Sonra:

```
git add -A && git commit -m "İçerik: <dosya> (n yazı, n tirat, n şiir, n kelime)" && git pull --rebase && git push
```

Bir paket asla sitede bir şeyi silmez ya da değiştirmez. Mevcut bir kaydın düzeltilmesi gerekiyorsa paketle değil panelden yapılır; böyle bir şey fark edersen `ozet`e not düş.

Çalışmanın sonunda tek paragrafla ne eklediğini (ya da neden eklemediğini) Türkçe yaz.
