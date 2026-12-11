# Düzeltme talimatı (Etimoloji Dedektifi raporları ve elle düzeltmeler)

Bu talimat, atölye bir dedektif raporundaki düzeltme promptunu Claude'a yapıştırdığında uygulanır. Amaç: rapordaki **bütün** bulguları, doğrulayarak siteye işlemek.

## Adımlar

1. Prompttaki rapor dosyasını aç (`denetim/YYYY-AA-GG.json`).
2. Her bulguyu **yeniden doğrula**: önerilen bilgiyi en az iki güvenilir kaynakla (Nişanyan, TDK, Clauson, Tietze, Kubbealtı, Etymonline vb.) kontrol et. Dedektif haklıysa düzeltmeyi uygula; haksızsa uygulama ve nedenini yaz. Körü körüne kopyalama.
3. `duzeltme/YYYY-AA-GG-<rapor tarihi>.json` dosyasını yaz (aynı adda dosya varsa sonuna `-2`, `-3` ekle):

```json
{
  "rapor": "denetim/2026-12-12.json",
  "duzeltmeler": [
    {"tur": "kelime", "adres": "ogretmen", "alanlar": {"o": "…", "zincir": [["…", "…"]], "hikaye": "<p>…</p>", "aile": "ögre-"}, "neden": "Kısa açıklama ve kaynak"}
  ],
  "uygulanmayanlar": [{"adres": "…", "neden": "…"}]
}
```

   - `tur`: kelime (ayrıca şiir/tirat için `siir`, `tirat`).
   - `adres`: sitedeki adres (sozluk-<adres>.html'deki kısım).
   - `alanlar`: yalnız değişen alanlar, **tam yeni değerleriyle** (alanın tamamı değişir; hikâye ya da zincir düzeltiliyorsa bütün hâlini yaz). İzin verilen alanlar: kelimede h, t, koken_dil, tema, kok, aile, a, o, zincir, hikaye, d, yanlis, akraba, kaynak, video; şiirde telif, metin, kaynak, ipucu, sozluk, ceviri, yil; tiratta telif, metin, kaynak, ipucu, baglam, ceviri.
   - Kök ailesi düzeltmelerinde aynı ailedeki her kelime için `aile` alanını birebir aynı ada getir.
   - Düzeltilen kelimenin içeriği (hikâye, zincir vb.) gelen/ klasöründeki paketlerde de varsa oraya dokunma; site kaydı düzeltilir, paketler arşivdir.
4. `python3 araclar/duzeltme_dogrula.py duzeltme/<dosya>.json` ile denetle, hataları düzelt.
5. `mevcut.json` → `aileler` bölümünü aile değişikliklerine göre güncelle.
6. `git add -A && git commit -m "Düzeltme: <dosya> (n kayıt)" && git pull --rebase && git push`.
7. Atölyeye kısaca yaz: kaç bulgu düzeltildi, hangileri neden uygulanmadı. Site düzeltmeyi en geç bir saat içinde uygular ve "Düzeltme uygulandı" e-postası gönderir; her kaydın eski hâli sunucuda saklanır.
