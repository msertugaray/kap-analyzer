# KAP Analyzer

Türkçe KAP (Kamuyu Aydınlatma Platformu) açıklamalarının şirket açısından **potansiyel finansal etkisini** (olumlu / olumsuz / nötr) sınıflandırma görevinde üç model ailesini karşılaştıran araştırma projesi:

1. **Geleneksel makine öğrenmesi:** TF-IDF + lojistik regresyon, TF-IDF + doğrusal SVM
2. **İnce ayarlı BERTurk**
3. **Büyük dil modelleri (LLM):** zero-shot, erişim uygunsa few-shot

TÜBİTAK 2209-A Üniversite Öğrencileri Araştırma Projeleri kapsamında, İstanbul Sağlık ve Teknoloji Üniversitesi Yazılım Mühendisliği bölümünde yürütülmektedir.

> Bu çalışma yatırım tavsiyesi veya fiyat tahmin hizmeti sunmaz.

## Araştırma soruları

- **AS1:** Aynı test kümesinde geleneksel ML, ince ayarlı BERTurk ve LLM yaklaşımlarının macro-F1 sonuçları nasıl farklılaşmaktadır?
- **AS2:** Hangi duyuru türleri ve sınıflarda hata oranları yükselmektedir?
- **AS3:** Performans ile işlem süresi / maliyet arasında nasıl bir denge bulunmaktadır?

**H0:** LLM yaklaşımı ile en iyi geleneksel ML / BERTurk modeli arasında macro-F1 bakımından fark yoktur.

## Etiket tanımı

Etiket, gerçekleşen hisse fiyatı yönüne göre **değil**, duyuru içeriğine göre şirket açısından beklenen potansiyel etkiye göre verilir.

| Etiket | Anlamı |
|---|---|
| Olumlu | Şirketin faaliyet / finansal görünümüne potansiyel katkı |
| Olumsuz | Potansiyel zarar veya risk |
| Nötr | Açık yön taşımayan veya yeterli bağlam sunmayan bildirim |

Ayrıntılı kurallar: [docs/ETIKETLEME_KILAVUZU.md](docs/ETIKETLEME_KILAVUZU.md) (sürüm 0.3, pilot öncesi taslak).

## Yöntem özeti

- 600–1.000 benzersiz duyuru, iki öğrenci bağımsız etiketler, üçüncü öğrenci uyuşmazlıkları çözer
- Etiketleyiciler arası uyum: Cohen kappa (hedef ≥ 0,70)
- Zaman sıralı bölme: yaklaşık %60 eğitim, %20 doğrulama, %20 test
- Birincil ölçüt macro-F1; ayrıca sınıf bazlı precision / recall / F1 ve karışıklık matrisi
- Model farkları: eşleştirilmiş bootstrap (%95 GA) ve McNemar testi
- Örnek başına gecikme, toplam süre ve tahmini maliyet kaydı

Deney kuralları: [docs/DENEY_PROTOKOLU.md](docs/DENEY_PROTOKOLU.md)

## Dokümanlar

- [Sistem mimarisi ve UML diyagramları](docs/MIMARI.md)
- [Etiketleme kılavuzu](docs/ETIKETLEME_KILAVUZU.md)
- [Deney protokolü](docs/DENEY_PROTOKOLU.md)
- [Pilot veri toplama rehberi](docs/VERI_TOPLAMA.md)
- [Pilot etiketleme süreci](docs/PILOT_ETIKETLEME.md)
- [Kurulum](docs/KURULUM.md)
- [Çalışma kuralları](docs/CALISMA_KURALLARI.md)

## İş paketleri

| İP | İş | Koordinasyon | Ay |
|---|---|---|---|
| 1 | Etiketleme kılavuzu ve pilot etiketleme | Ekip | 1 |
| 2 | Veri toplama, temizleme ve etiketleme | Helen Benzer | 2–3 |
| 3 | Geleneksel ML ve BERTurk | Sertuğ Aray | 3–4 |
| 4 | LLM deneyleri | Alper Şahin | 4–5 |
| 5 | Karşılaştırmalı değerlendirme ve hata analizi | Ekip | 5–6 |

Danışman: Azer Çelikten

## Klasör yapısı

```
kap-analyzer/
├── data/
│   ├── raw/          # Ham KAP içeriği — git'e gönderilmez
│   ├── processed/    # Temizlenmiş veri ve bölmeler — git'e gönderilmez
│   └── labels/       # Etiketleme dosyaları
├── docs/             # Kılavuz, protokol, tasarım dokümanı, UML
├── notebooks/        # Keşif, Colab eğitim defterleri
├── src/
│   └── kap_analyzer/ # Projenin Python kodu
├── tests/
└── requirements.txt
```

## Kurulum

Ayrıntılı adımlar: [docs/KURULUM.md](docs/KURULUM.md)

```bash
git clone https://github.com/msertugaray/kap-analyzer.git
cd kap-analyzer
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## Çalışma kuralları

Branch, pull request ve etiketleme dosyası düzeni: [docs/CALISMA_KURALLARI.md](docs/CALISMA_KURALLARI.md)

## Veri ve lisans

KAP içeriği depoya eklenmez. Etiketli veri ve metadata, KAP'ın yeniden kullanım koşullarının izin verdiği ölçüde paylaşılacaktır.
