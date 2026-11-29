# Sistem mimarisi ve UML diyagramları

Bu doküman KAP Analyzer'ın bileşenlerini, etiketleme sürecini, kod yapısını, deney akışını ve veri modelini tanımlar. Diyagramlar TÜBİTAK 2209-A araştırma önerisindeki iş paketlerine (İP1–İP5) göre hazırlanmıştır.

Kaynak dosyalar `docs/diagramlar/` klasöründedir. GitHub Mermaid diyagramlarını bu sayfada doğrudan çizer; tasarım dokümanı ve sunum için PNG sürümleri de aynı klasörde bulunur.

## 1. Sistem mimarisi

Sistem dört katmandan oluşan bir veri işleme hattıdır. Her katman bir önceki katmanın çıktısını kullanır, katmanlar arasında yalnızca dosya (CSV / Parquet) üzerinden veri aktarılır. Bu sayede her ekip üyesi kendi katmanında bağımsız çalışabilir.

```mermaid
flowchart TD
    KAP[("KAP<br/>kap.org.tr")]

    subgraph VERI["1 · Veri katmanı (İP2)"]
        direction LR
        TOPLA["Toplayıcı<br/><i>collector</i>"] --> TEMIZ["Temizleme ve<br/>tekrar ayıklama<br/><i>preprocess</i>"] --> DB[("Veri deposu<br/>CSV / Parquet")]
    end

    subgraph ETIKET["2 · Etiketleme katmanı (İP1–İP2)"]
        direction LR
        KILAVUZ[/"Etiketleme<br/>kılavuzu"/] -.-> ETK["Etiketleyici A + B<br/>bağımsız"] --> KAPPA{"Cohen kappa<br/>≥ 0,70 ?"}
        KAPPA -- evet --> HAKEM["Hakem<br/>uyuşmazlıkları çözer"]
        KAPPA -- hayır --> REV["Kılavuz revizyonu"] -.-> KILAVUZ
    end

    BOL["Zaman sıralı bölme · %60 eğitim / %20 doğrulama / %20 test · dondurulur"]

    subgraph MODEL["3 · Model katmanı (İP3–İP4)"]
        direction LR
        ML["Geleneksel ML<br/>TF-IDF + LR / SVM"]
        BERT["BERTurk<br/>ince ayar · Colab"]
        LLM["LLM<br/>zero-shot / few-shot"]
    end

    subgraph DEG["4 · Değerlendirme katmanı (İP5)"]
        direction LR
        MET["Metrikler<br/>macro-F1 · sınıf bazlı"] --> IST["Bootstrap %95 GA<br/>McNemar"] --> HATA["Hata analizi<br/>süre / maliyet"]
    end

    UI["Streamlit arayüzü"]

    KAP --> TOPLA
    DB --> ETK
    HAKEM --> BOL
    BOL --> ML & BERT & LLM
    ML & BERT & LLM --> MET
    HATA --> UI

    classDef dis fill:#f4f4f4,stroke:#888
    classDef kritik fill:#fff4e5,stroke:#c77d00
    class KAP,UI dis
    class BOL,KAPPA kritik
```

| Katman | Sorumluluk | İP | Koordinasyon |
|---|---|---|---|
| Veri | KAP'tan duyuruları toplamak, temizlemek, tekrarları ayıklamak | İP2 | Helen |
| Etiketleme | Kılavuz, çift bağımsız etiketleme, hakemlik, kappa | İP1–İP2 | Ekip |
| Model | TF-IDF + LR / SVM, BERTurk, LLM | İP3–İP4 | Sertuğ, Alper |
| Değerlendirme | Metrikler, bootstrap, McNemar, hata analizi | İP5 | Ekip |

Turuncu kutular deneyin geçerliliği için kritik noktalardır: kappa eşiği etiket kalitesini, dondurulan bölme ise test kümesinin sızıntıdan korunmasını garanti eder.

## 2. Etiketleme süreci

Her parti iki kişi tarafından bağımsız etiketlenir, üçüncü kişi uyuşmazlıkları çözer. Kappa eşiğin altında kalırsa kılavuz revize edilir ve parti yeniden etiketlenir.

```mermaid
flowchart TD
    A([Parti hazır<br/>örn. 50 duyuru]) --> B[Roller atanır<br/>A, B etiketleyici, C hakem]
    B --> C1[A bağımsız etiketler<br/>etiket_A.csv]
    B --> C2[B bağımsız etiketler<br/>etiket_B.csv]
    C1 --> D[Cohen kappa hesaplanır]
    C2 --> D
    D --> E{kappa ≥ 0,70 ?}
    E -- Hayır --> F[Uyuşmazlıklar birlikte incelenir]
    F --> G[Kılavuz revize edilir<br/>sürüm numarası artar]
    G --> H[Yeni parti olarak<br/>yeniden etiketleme]
    H --> B
    E -- Evet --> I[Hakem yalnızca farklı<br/>etiketleri değerlendirir<br/>hakem.csv]
    I --> J[Nihai etiket ve gerekçe]
    J --> K{Belirsiz olarak<br/>işaretli mi?}
    K -- Evet --> L[Belirsiz vakalar<br/>ayrıca raporlanır]
    K -- Hayır --> M([Referans veri kümesine eklenir])
    L --> M
    M --> N[Roller bir sonraki parti<br/>için döndürülür]
```

## 3. Kullanım durumu diyagramı

![Kullanım durumu diyagramı](diagramlar/06_kullanim_durumlari.png)

Kaynak: `diagramlar/06_kullanim_durumlari.dot` (Graphviz).

## 4. Sınıf diyagramı

Dört model aynı `Siniflandirici` arayüzünü uygular. Böylece `Deney` ve `Degerlendirici` sınıfları hangi modelin çalıştığını bilmeden hepsini aynı şekilde eğitir, test eder ve karşılaştırır. Bu, deney protokolündeki "aynı koşullarda karşılaştırma" ilkesinin kod karşılığıdır.

```mermaid
classDiagram
    direction LR

    class Duyuru {
        +str bildirim_id
        +str sirket_kodu
        +datetime yayin_zamani
        +str kategori
        +str konu
        +str baslik
        +str metin
        +str url
    }

    class KapToplayici {
        +listele(baslangic, bitis) list~str~
        +indir(bildirim_id) Duyuru
        -ham_kaydet(bildirim_id, html)
    }

    class Temizleyici {
        +temizle(Duyuru) Duyuru
        +kisisel_veri_ayikla(str) str
        +tekrarlari_bul(list~Duyuru~) list~tuple~
    }

    class Etiket {
        +str bildirim_id
        +str etiketleyici
        +Sinif etiket
        +bool belirsiz
        +str not
    }

    class Sinif {
        <<enumeration>>
        OLUMLU
        OLUMSUZ
        NOTR
    }

    class EtiketPartisi {
        +str parti_adi
        +str kilavuz_surumu
        +kappa() float
        +uyusmazliklar() list~str~
        +nihai_etiketler() DataFrame
    }

    class VeriBolucu {
        +float egitim_orani
        +float dogrulama_orani
        +bol(DataFrame) Bolme
        +dondur(yol)
    }

    class Siniflandirici {
        <<abstract>>
        +str ad
        +egit(X, y)*
        +tahmin_et(list~str~)* list~Sinif~
    }

    class TfidfLojistik {
        +TfidfVectorizer vektorlestirici
        +float C
        +str sinif_agirligi
    }
    class TfidfSVM {
        +TfidfVectorizer vektorlestirici
        +float C
        +str sinif_agirligi
    }
    class Bolme {
        +DataFrame egitim
        +DataFrame dogrulama
        +DataFrame test
    }
    class BERTurkSiniflandirici {
        +str model_adi
        +float ogrenme_orani
        +int epoch
    }
    class LLMSiniflandirici {
        +str model_surumu
        +str istem
        +list few_shot_ornekleri
        +float sicaklik
    }

    class Deney {
        +str deney_id
        +str commit
        +int seed
        +dict ayarlar
        +calistir(Siniflandirici, Bolme) Sonuc
    }

    class Sonuc {
        +list~Sinif~ tahminler
        +float sure_sn
        +float tahmini_maliyet
    }

    class Degerlendirici {
        +macro_f1(Sonuc) float
        +sinif_bazli(Sonuc) DataFrame
        +karisiklik_matrisi(Sonuc) ndarray
        +bootstrap_fark(Sonuc, Sonuc) tuple
        +mcnemar(Sonuc, Sonuc) float
        +hata_analizi(Sonuc) DataFrame
    }

    KapToplayici ..> Duyuru : üretir
    Temizleyici ..> Duyuru : dönüştürür
    EtiketPartisi "1" o-- "*" Etiket
    Etiket --> Sinif
    Etiket --> Duyuru
    VeriBolucu ..> EtiketPartisi : nihai etiketleri kullanır
    VeriBolucu ..> Bolme : üretir
    Deney --> Bolme
    Siniflandirici <|-- TfidfLojistik
    Siniflandirici <|-- TfidfSVM
    Siniflandirici <|-- BERTurkSiniflandirici
    Siniflandirici <|-- LLMSiniflandirici
    Deney --> Siniflandirici
    Deney ..> Sonuc : üretir
    Degerlendirici ..> Sonuc : değerlendirir
```

Planlanan paket yapısı:

```
src/kap_analyzer/
├── toplama.py        # KapToplayici
├── temizleme.py      # Temizleyici
├── etiketleme.py     # Etiket, EtiketPartisi, kappa
├── bolme.py          # VeriBolucu, Bolme
├── modeller/
│   ├── temel.py      # Siniflandirici (soyut sınıf)
│   ├── tfidf.py      # TfidfLojistik, TfidfSVM
│   ├── berturk.py    # BERTurkSiniflandirici
│   └── llm.py        # LLMSiniflandirici
├── deney.py          # Deney, Sonuc
└── degerlendirme.py  # Degerlendirici
```

## 5. Deney sekans diyagramı

Bir modelin deneyden geçişi. Ayar ve istem seçimi yalnızca doğrulama kümesiyle yapılır; test kümesi ayarlar sabitlendikten sonra tek bir kez kullanılır.

```mermaid
sequenceDiagram
    autonumber
    actor A as Araştırmacı
    participant D as Deney
    participant B as VeriBolucu
    participant M as Siniflandirici
    participant G as Degerlendirici
    participant K as Deney kaydı

    A->>D: deney tanımla (model, ayarlar, seed=42)
    D->>B: dondurulmuş bölmeyi yükle
    B-->>D: eğitim / doğrulama / test

    rect rgba(120,120,120,0.08)
    note over D,M: Ayar seçimi — yalnızca doğrulama kümesi
    loop her aday ayar / istem
        D->>M: egit(eğitim)
        D->>M: tahmin_et(doğrulama)
        M-->>D: tahminler
        D->>G: macro_f1(doğrulama)
        G-->>D: skor
    end
    D->>D: en iyi ayarı / istemi sabitle
    end

    rect rgba(200,80,60,0.08)
    note over D,M: Test kümesi — tek seferlik
    D->>M: tahmin_et(test)
    M-->>D: tahminler + süre + maliyet
    end

    D->>G: metrikler, karışıklık matrisi
    G-->>D: Sonuc
    D->>K: tarih, commit, model sürümü, ayarlar, sonuç
    A->>G: modeller arası karşılaştırma
    G-->>A: bootstrap %95 GA, McNemar p-değeri
```

## 6. Veri modeli

Veriler başlangıçta CSV / Parquet dosyalarında tutulur. Tablolar ve ilişkiler aşağıdaki gibidir; ileride SQLite'a geçilirse şema aynen kullanılabilir.

```mermaid
erDiagram
    DUYURU ||--o{ ETIKET : "etiketlenir"
    DUYURU ||--o| HAKEM_KARARI : "uyuşmazlıkta"
    DUYURU ||--|| BOLME : "atanır"
    DUYURU ||--o{ TAHMIN : "tahmin edilir"
    PARTI ||--o{ ETIKET : "içerir"
    PARTI ||--o{ HAKEM_KARARI : "içerir"
    DENEY ||--o{ TAHMIN : "üretir"

    DUYURU {
        string bildirim_id PK
        string sirket_kodu
        datetime yayin_zamani
        string kategori
        string konu
        string baslik
        text metin
        string url
        bool tekrar_mi
    }
    PARTI {
        string parti_adi PK
        string kilavuz_surumu
        string etiketleyici_A
        string etiketleyici_B
        string hakem
        float kappa
    }
    ETIKET {
        string bildirim_id FK
        string parti_adi FK
        string etiketleyici
        string etiket
        bool belirsiz
        string notlar
    }
    HAKEM_KARARI {
        string bildirim_id FK
        string parti_adi FK
        string nihai_etiket
        string gerekce
    }
    BOLME {
        string bildirim_id FK
        string kume "egitim / dogrulama / test"
    }
    DENEY {
        string deney_id PK
        string model_ailesi
        string model_surumu
        string commit
        int seed
        json ayarlar
        datetime tarih
    }
    TAHMIN {
        string deney_id FK
        string bildirim_id FK
        string tahmin
        float sure_ms
    }
```

- `ETIKET` tablosu her duyuru için iki satır içerir (iki etiketleyici).
- `HAKEM_KARARI` yalnızca iki etiketin farklı olduğu duyurular için oluşur.
- `BOLME` bir kez oluşturulur ve dondurulur (bkz. [DENEY_PROTOKOLU.md](DENEY_PROTOKOLU.md)).
- `TAHMIN` her deney için test kümesindeki her duyuruya bir satır içerir; bootstrap ve McNemar bu tablo üzerinden hesaplanır.

## Diyagramları güncellemek

Mermaid kaynağını değiştirdikten sonra PNG'yi yeniden üretmek için:

```bash
npx -p @mermaid-js/mermaid-cli mmdc -i docs/diagramlar/01_sistem_mimarisi.mmd -o docs/diagramlar/01_sistem_mimarisi.png -b white -s 2
dot -Tpng -Gdpi=170 docs/diagramlar/06_kullanim_durumlari.dot -o docs/diagramlar/06_kullanim_durumlari.png
```

Hızlı düzenleme için Mermaid kaynağını https://mermaid.live adresine yapıştırabilirsiniz.
