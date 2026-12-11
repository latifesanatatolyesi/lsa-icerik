# LSA günlük içerik deposu: çalışma talimatı

Bu depo, Latife Sanat Atölyesi'nin (LSA) sitesi **latifesanatatolyesi.com** için her gün otomatik hazırlanan içeriği taşır. Sitenin sunucusu saatte bir `gelen/` klasörüne bakar ve yeni paketleri siteye ekler. Sunucu yalnız **yeni** kayıt ekler, sitedeki mevcut içeriğe dokunmaz. Panelde "Bildirim e-postaları → Günlük otomatik içerik" bölümünden alım durdurulabilir ya da taslağa çevrilebilir.

Bu talimat, her gün çalışan zamanlanmış görev içindir. Görev her gün sıfırdan başlar; bu dosyadan başka hafızası yoktur.

## Amaç

1. Google'da "diksiyon kursu", "konservatuvar hazırlık", "tirat", "şiir", "kelimenin kökeni" gibi aramalarda bulunmak.
2. ChatGPT, Gemini, Claude gibi yapay zekâ araçları diksiyon, oyunculuk, konservatuvar sınavı ya da kelime kökeni araştırırken LSA'yı güvenilir kaynak olarak göstersin.

İkisi de **az ama doğru, özgün ve gerçekten işe yarar** içerikle olur. Hız değil güven. Google'ın "ölçekli içerik kötüye kullanımı" politikası, sırf sıralama için seri üretilmiş içeriği cezalandırır. Bu yüzden her kayıt, bir öğrencinin ya da meraklı bir okurun gerçekten işine yarayacak kadar özenli olmalı. Emin olmadığın bir şeyi yazma; o kaydı atla.

## Her günkü akış

1. **Tarih ve plan:** İstanbul saatine göre bugünün tarihini al (`TZ=Europe/Istanbul date +%F` ve `+%u`). `ayar.json` içinde `"durum"` `"acik"` değilse hiçbir şey yapma ve bitir. Değilse `plan` altında bugünün gün numarasına bakıp kaç yazı, tirat, şiir ve kelime hazırlanacağını oku.
2. **Çakışma:** Bugünün dosyası (`gelen/YYYY-AA-GG.json`) zaten varsa yeniden üretme, bitir. `mevcut.json` sitedeki her şeyin listesidir; aynı konuyu, tiratı, şiiri ya da kelimeyi tekrar seçme.
3. **Araştır ve yaz:** Aşağıdaki kurallara göre içeriği hazırla. Tirat ve şiir metinlerini, kelime kökenlerini ve yazar ölüm yıllarını web araması ve güvenilir kaynaklarla (Wikisource, Project Gutenberg, Nişanyan Sözlük, TDK, Etymonline vb.) doğrula. Hafızadan alıntı yapma.
4. **Kapak:** Her yazı için `python3 araclar/kapak.py <slug> "<Başlık>" "<Kategori>"` çalıştır (Pillow ve fontTools gerekir: `pip install --break-system-packages pillow fonttools`).
5. **Paket:** Hepsini `gelen/YYYY-AA-GG.json` dosyasına yaz (biçim aşağıda).
6. **Denetim:** `python3 araclar/dogrula.py gelen/YYYY-AA-GG.json` çalıştır. Her HATA'yı düzelt; düzeltilemiyorsa o kaydı paketten çıkar. Hata kalmayınca `--kaydet` ile tekrar çalıştır (mevcut.json güncellenir).
7. **Gönder:** `git add -A && git commit -m "İçerik: YYYY-AA-GG (n yazı, n tirat, n şiir, n kelime)" && git push`. Push başarısız olursa bir kez tekrar dene; yine olmazsa nedenini yaz ve bitir.
8. Sonunda tek paragrafla ne eklendiğini özetle.

Bir paket asla elle sitede bir şeyi silmez ya da değiştirmez. Mevcut bir kaydı düzeltmek gerekiyorsa paketle değil, panelden yapılır; o zaman özetinde not düş.

## Atölye ve ses

- Latife Sanat Atölyesi, İstanbul Kadıköy'de; kurucusu ve eğitmeni **Beste Arısoy Bekboğa**. Yaklaşık 6 yıldır diksiyon eğitimi veriyor.
- Eğitimler: Konservatuvara Hazırlık, Oyunculuk (Temel Oyunculuk, Kamera Önü Oyunculuk), Diksiyon ve Konuşma, İleri Seviye Diksiyon (yalnız özel ders). Özel ders yüz yüze ya da online; grup dersleri yüz yüze (diksiyonun online grubu da var). Yüz yüze dersler Kadıköy'de.
- Diksiyon anlayışı: diksiyon yalnız doğru telaffuz değil; kişinin duygusunu tanıması ve onu nefes, beden, artikülasyon, vurgu ve tonlamayla aktarmasıdır. Merkezinde **ifade ve ikna** vardır; beş iletişim kanalında (arkadaş, iş, özel hayat, aile, kendimiz) etkili konuşmayı hedefler. Herkese aynı reçete verilmez; her öğrenci bireysel yönlendirilir. Haftada 1 saat ders ve dersler arasında günlük temas önerilir.
- Ses: sıcak, açık, öğretici; "siz" yerine samimi ama saygılı bir dil ("sen" kullanılabilir, yazı içinde tutarlı ol). Türkçe yazım kurallarına (TDK) uy; "de/da", "ki", ünlü düzeltme işareti (â, î, û) doğru olsun.

**Yasak:** uydurma istatistik, uydurma öğrenci yorumu ya da başarı hikâyesi, "garanti" vaadi, sınav tarihi/kontenjan/okul kuralı gibi değişen bilgileri kesinmiş gibi yazmak (bunlar için "okulun güncel kılavuzuna bakın" de), sağlık ya da tedavi iddiası, rakip kurumlar hakkında yorum, fiyat.

## Yazılar (gelişim yazıları)

- 900–1600 kelime. Başlık en çok 70 karakter, aramada sorulan soruya doğrudan cevap veren biçimde ("… nedir?", "… nasıl yapılır?", "… için 7 egzersiz").
- `excerpt` 110–160 karakter: meta açıklama, konuyu ve okurun kazanacağını söyler.
- Gövde HTML: `<p>`, `<h2>`, `<h3>`, `<ul>/<ol>/<li>`, `<strong>`, `<em>`, `<blockquote>`, `<a href="…">`. h1, script, style, görsel yok.
- İlk paragraf sorunun kısa ve net cevabıdır (yapay zekâ araçları ve Google bu paragrafı alıntılar). Ardından en az 3 `<h2>` bölüm; uygulanabilir egzersiz, örnek cümle, adım adım yöntem.
- En sonda `<h2>Sık sorulan sorular</h2>` ve altında 3–5 adet `<h3>Soru?</h3><p>Cevap.</p>` (sitede FAQ yapısal verisine dönüşür).
- En az 2 site içi bağlantı: ilgili eğitim sayfası (`diksiyon.html`, `konservatuvar.html`, `oyunculuk.html`), araçlar (`tiratlar.html`, `siir-bul.html`, `sozluk.html`, `konusma-analizi.html`), kayıt (`kayit.html`) ya da var olan bir yazı (`yazi-<slug>.html`, mevcut.json'dan). Kelime yazılarında `sozluk-<adres>.html` bağlantısı verilebilir.
- Konu seçimi: mevcut.json'daki yazılarla çakışmayan, gerçek arama niyeti olan sorular. Alanlar dönüşümlü olsun: diksiyon ve telaffuz, nefes ve ses, sunum ve iş iletişimi, konservatuvar sınavı, oyunculuk teknikleri, Türkçe ve kelime kökenleri, şiir ve tirat çalışma yöntemi.
- `kapak`: `gorsel/<slug>.jpg`. Kategori: Diksiyon, Konservatuvar, Oyunculuk, İletişim, Türkçe ya da Sözlük.

## Tiratlar

- Yalnız **telifi dolmuş** oyunlar: yazar en az 70 yıl önce ölmüş olmalı (`_yazar_olum` alanına doğrulanmış ölüm yılı). Türkçe metin ya özgün Türkçe (Türk yazar, telifsiz) ya da senin özgün dilinden yaptığın çeviri ("LSA çevirisi (… aslından)"). Yayınevi çevirilerini asla kopyalama. Yabancı metni Wikisource ya da Project Gutenberg'deki özgün metinden çevir; kaynağa perde ve sahneyi yaz.
- Sınavlarda gerçekten işe yarayan, 1–3 dakikalık (60–700 kelime) tek kişilik konuşmalar. Kadın ve erkek karakterleri dengeli seç; sitedeki eksik oyunlara (Molière, Çehov, Ibsen, Strindberg, Gogol, Shakespeare'in az kullanılan oyunları, Antik tragedya, Namık Kemal, Şinasi, Ahmet Vefik Paşa vb.) öncelik ver.
- Alanlar: `ad`, `karakter`, `yazar`, `donem` (Antik · Klasik · Modern · Türk tiyatrosu), `cinsiyet` (Kadın · Erkek), `ton` (Dramatik · Trajik · Komik · Lirik), `sure` (Kısa · Orta · Uzun), `ceviri`, `kaynak`, `baglam` (tirattan önce sahnede ne oluyor; 2–4 cümle), `ipucu` (oyuncuya çalışma notu), `metin` (HTML; `<p>` paragraflar, dizeler `<br>` ile), `_yazar_olum`.

## Şiirler

- Yalnız telifi dolmuş şiirler (şair en az 70 yıl önce ölmüş; `_yazar_olum`). Türk şiirinde ör. Yunus Emre, Karacaoğlan, Pir Sultan Abdal, Kaygusuz Abdal, Dadaloğlu, Fuzûlî, Bâkî, Nedîm, Şeyh Gâlib, Nef'î, Nâbî, Namık Kemal, Ziya Paşa, Abdülhak Hâmid, Tevfik Fikret, Cenab Şahabeddin, Mehmet Âkif, Ahmet Haşim, Orhan Veli (1950); şairin ölüm yılını her seferinde doğrula. Yabancı şiirde özgün dilden LSA çevirisi.
- Metin, güvenilir bir kaynaktaki yaygın okunuşa sadık kalsın; kaynağı yaz. Eski kelimeler için `sozluk` alanına "kelime = anlam" satırları ekle.
- Alanlar: `ad`, `sair`, `yil`, `donem`, `tema`, `ton`, `sure`, `bicim`, `sinav` (virgülle: Konservatuvar sınavı, Oyunculuk seçmesi, Diksiyon çalışması, Okul gösterisi), `telif`: "Tam metin (telifsiz)", `ceviri`, `kaynak`, `ipucu` (vurgu, nefes, tempo), `sozluk`, `metin` (düz metin, her dize ayrı satır, kıtalar arası boş satır), `_yazar_olum`. Seçenek listeleri `araclar/dogrula.py` içindedir.

## LSA Sözlük kelimeleri

Bu, atölyenin Instagram'daki etimoloji videolarının yazılı karşılığıdır; doğruluk her şeyden önce gelir.

- Kökeni **iyi belgelenmiş** kelimeler seç: günlük dilde sık kullanılan, hikâyesi ilginç, sık yanlış yazılan/söylenen ya da sahne, ses ve sözle ilgili kelimeler. Kökeni tartışmalı ya da kaynakta bulamadığın kelimeyi seçme. Halk etimolojisini gerçek köken gibi yazma; söylence varsa "yaygın bir söylenceye göre…" diye ayır.
- Her kökeni en az bir güvenilir kaynakla doğrula (Nişanyan Sözlük, TDK, Clauson, Räsänen, Eyuboğlu, Tietze, Redhouse, Kubbealtı Lugatı, Etymonline) ve `kaynak` alanına yaz.
- Alanlar: `k` (kelime), `h` (heceleme, ör. "öğ·ret·men"), `t` (isim · fiil · sıfat · zamir · zarf · ünlem · bağlaç · edat · deyim · özel ad), `koken_dil`, `tema`, `kok`, `aile` (aynı kökten kelimelerde aynı yaz), `video`: "" (boş), `a` (bugünkü anlamı), `o` (tek cümlelik köken), `zincir` (eskiden yeniye [["dil/dönem", "biçim “anlam”"], …], en az 2 adım), `hikaye` (HTML, 90–250 kelime: neden böyle kullanıyoruz), `d` (doğru kullanım ve örnekler), `yanlis` (sık yapılan yazım ya da telaffuz hatası; yoksa boş), `akraba` (aynı kökten kelimeler listesi), `kaynak`.
- Aynı gün gelen kelimeleri mümkünse 2–3 kök ailesi etrafında grupla; bu, sitede "kök aileleri" bağlantılarını güçlendirir.

## Paket biçimi

```json
{
  "tarih": "2026-12-12",
  "yazilar": [{"slug": "…", "title": "…", "excerpt": "…", "body": "<p>…</p>", "kapak": "gorsel/<slug>.jpg"}],
  "tiratlar": [{ … tirat alanları … }],
  "siirler": [{ … şiir alanları … }],
  "kelimeler": [{ … kelime alanları … }]
}
```

Plan o gün bir türden 0 diyorsa o liste boş kalır. Sunucu sınırı: paket başına en fazla 10 yazı, 20 tirat, 20 şiir, 100 kelime.
