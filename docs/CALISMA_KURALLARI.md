# Çalışma kuralları

## Branch düzeni

- `main` her zaman çalışır durumda olur. Doğrudan `main`'e commit atılmaz.
- Her iş için yeni bir branch açılır. İsim formatı: `tur/kisa-aciklama`
  - `feature/kap-scraper`
  - `fix/tarih-formati`
  - `docs/etiketleme-kilavuzu`

## Bir işin akışı

1. Güncel `main`'i çek:
   ```bash
   git checkout main
   git pull
   ```
2. Yeni branch aç:
   ```bash
   git checkout -b feature/kap-scraper
   ```
3. Çalış, küçük ve anlamlı commit'ler at:
   ```bash
   git add .
   git commit -m "KAP bildirim listesini çeken fonksiyon eklendi"
   ```
4. Branch'i GitHub'a gönder:
   ```bash
   git push -u origin feature/kap-scraper
   ```
5. GitHub'da pull request aç, ekipten en az bir kişi baksın.
6. Onaydan sonra `main`'e birleştir ve branch'i sil.

## Commit mesajları

Türkçe, kısa ve ne yapıldığını anlatan cümleler: "Temizleme fonksiyonuna HTML etiketi silme eklendi". "güncelleme", "fix" gibi tek kelimelik mesajlardan kaçının.

## Asla depoya gönderilmeyecekler

- `.env` dosyası ve API anahtarları
- `data/raw/` ve `data/processed/` içeriği (depo public)
- `.venv/` klasörü
- Eğitilmiş model ağırlıkları (`models/`)

Yanlışlıkla bir API anahtarı gönderilirse anahtarı hemen sağlayıcının panelinden iptal edip yenisini oluşturun. Commit'i silmek yeterli değildir, geçmişte kalır.

## Etiketleme dosyaları

Her duyuruyu iki kişi bağımsız etiketler, üçüncü kişi uyuşmazlıkları çözer. Roller partiden partiye döner.

Her parti için `data/labels/<parti>/` klasörü açılır (örnek: `data/labels/pilot/`, `data/labels/parti_01/`):

| Dosya | Kim doldurur | Sütunlar |
|---|---|---|
| `etiket_<isim>.xlsx` | Etiketleyici (2 kişi, ayrı dosyalar; `etiket_paketi` scripti üretir) | `bildirim_id, etiket, belirsiz, dayanak, not` |
| `hakem.xlsx` | Üçüncü kişi (`kappa uyum` scripti üretir) | `bildirim_id, nihai_etiket, gerekce` |

- `etiket`: `olumlu`, `olumsuz` veya `notr`
- `belirsiz`: emin olunmayan durumlarda `1`, aksi halde `0`
- `dayanak`: kararı veren kılavuz kuralı (örn. `K4`, `tablo:dava`); bkz. [ETIKETLEME_KILAVUZU.md](ETIKETLEME_KILAVUZU.md)
- Kappa hesaplanana kadar diğer etiketleyicinin dosyası **açılmaz**.
- Hakem yalnızca iki etiketin farklı olduğu satırları değerlendirir ve gerekçesini yazar.
- Parti bittikten sonra dosyalar değiştirilmez. Kılavuz revizyonu sonrası yeniden etiketleme yeni bir parti olarak açılır.

Adım adım süreç: [PILOT_ETIKETLEME.md](PILOT_ETIKETLEME.md)

Rol dağılımı örneği:

| Parti | Etiketleyici A | Etiketleyici B | Hakem |
|---|---|---|---|
| pilot | Sertuğ | Claude (LLM, bkz. PILOT_ETIKETLEME.md) | Alper |
| parti_01 | Sertuğ | Alper | Helen |
| parti_02 | Alper | Helen | Sertuğ |
