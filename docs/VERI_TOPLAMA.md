# Pilot veri toplama rehberi

İP1 pilot etiketlemesi için 50 KAP duyurusu elle toplanır. Bu rehber toplama sürecini ve şablonun nasıl doldurulacağını anlatır.

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `data/sablonlar/KAP_pilot_veri_toplama.xlsx` | Doldurulacak Excel şablonu (açılır listeler, otomatik dağılım kontrolü) |
| `data/sablonlar/duyurular_sema.csv` | Aynı sütunların CSV başlığı (Excel kullanmayanlar için) |
| `src/kap_analyzer/araclar/veri_kontrol.py` | Doldurulan dosyayı kontrol edip CSV'ye çeviren script |
| `src/kap_analyzer/araclar/sablon_olustur.py` | Excel şablonunu yeniden üreten script |

## Adımlar

1. Şablonu kendi bilgisayarına kopyala (depodaki dosyayı doğrudan doldurma).
2. kap.org.tr'de bir bildirim aç. Adres çubuğundaki `.../Bildirim/1234567` numarası `bildirim_id` olur.
3. `Duyurular` sayfasında sarı satırlara bilgileri gir; açılır listesi olan sütunlarda listeden seç.
4. Bildirimde ek dosya varsa indir ve `data/raw/pilot/ekler/<bildirim_id>.pdf` olarak kaydet.
5. `Dağılım` sayfasından hedeflere ne kadar yaklaştığını takip et.
6. Bitince dosyayı ekiple **özel kanaldan** paylaş. Ardından kontrol scriptini çalıştır:

   ```bash
   python -m kap_analyzer.araclar.veri_kontrol KAP_pilot_veri_toplama.xlsx
   ```

   Script boş alanları, tarih/saat biçimini, url ile `bildirim_id` uyumunu, tekrar eden bildirimleri, çok kısa metinleri ve kişisel veri şüphesini kontrol eder. Hata yoksa `data/raw/pilot/duyurular_pilot.csv` dosyasını oluşturur.

   > Not: `src` klasörünü Python yoluna eklemek için komutu proje kökünden `set PYTHONPATH=src` (Windows) veya `PYTHONPATH=src` (macOS/Linux) ile çalıştır.

## Alanlar

| Sütun | Zorunlu | Açıklama |
|---|---|---|
| `bildirim_id` | ✓ | KAP bildirim numarası |
| `url` | ✓ | Bildirimin tam adresi |
| `sirket_kodu` | ✓ | Borsa kodu (örn. THYAO) |
| `sirket_adi` | ✓ | Şirketin KAP'taki adı |
| `endeks` | ✓ | BIST 30 / BIST 100 (BIST 30 dışı) / BIST 100 dışı — ölçek çeşitliliği için |
| `yayin_tarihi` | ✓ | GG.AA.YYYY |
| `yayin_saati` | ✓ | SS:DD — seans dışı bildirimleri ayırmak için |
| `bildirim_tipi` | ✓ | Özel Durum Açıklaması / Diğer |
| `konu` | ✓ | KAP'taki "Konu" alanı, aynen |
| `konu_grubu` | ✓ | Ekibin gruplaması (13 grup); dağılım kontrolü ve hata analizi için |
| `baslik` |  | Başlık / özet satırı |
| `metin` | ✓ | Açıklamanın tam metni |
| `ek_var_mi` | ✓ | Evet / Hayır |
| `ek_dosya_adi` |  | İndirilen ekin dosya adı |
| `duzeltme_mi` | ✓ | Önceki bildirimi düzelten / güncelleyen bildirim mi |
| `kisisel_veri` | ✓ | Metinde kişisel veri var mı (temizleme aşamasında ayıklanacak) |
| `toplayan` | ✓ | Toplayan kişi |
| `toplama_tarihi` | ✓ | Satırın doldurulduğu tarih |
| `notlar` |  | Yalnızca teknik notlar |

Kontrol scripti CSV'ye çevirirken iki türetilmiş alan ekler: `yayin_zamani` (YYYY-AA-GG SS:DD) ve `seans_disi` (10:00 öncesi veya 18:00 sonrası).

## Seçim ölçütleri

- **Şirket:** en az 8–10 farklı şirket, tek şirketten en fazla 6 duyuru.
- **Ölçek:** üç endeks grubundan da şirketler. Aynı tutarlı bir sözleşme küçük şirket için önemli, büyük şirket için sınırlı etki taşıyabilir; kılavuzun bu durumu çözebilmesi için örnek gerekir.
- **Konu:** `Dağılım` sayfasındaki hedefler (toplam 44; kalan 6 serbest). Rutin bildirimler nötr sınıf için önemlidir.
- **Zorluk:** açık olumlu, açık olumsuz, nötr ve yorumu zor duyurular birlikte. Yalnızca çarpıcı haberlerin seçilmesi kappa değerini yapay olarak yükseltir.
- **Özel durumlar:** en az 5 seans dışı, 5 ek dosyalı ve 1–2 düzeltme bildirimi.
- **Zaman:** son 1–2 yıla yayılmış.

## Kurallar

- **Etiket verilmez.** Toplayan kişi olumlu / olumsuz / nötr yorumu yapmaz, notlara da yazmaz; etiketleme ayrı ve bağımsız yapılır.
- **KAP içeriği GitHub'a yüklenmez.** Depo herkese açık. Doldurulmuş şablon, ham sayfalar ve ekler yalnızca `data/raw/` altında tutulur (git bu klasörü yok sayar) ve ekip içinde özel kanaldan paylaşılır.
- KAP'ın kullanım koşulları belgelenecek; toplama sırasında siteye otomatik ve yoğun istek gönderilmez.
