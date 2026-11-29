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
        KAPPA -- evet --> HAKEM["Referans etiket<br/>uzlaşı veya hakem"]
        KAPPA -- hayır --> REV["Kılavuz revizyonu"] -.-> KILAVUZ
        HAKEM -.-> UZM["Uzman kontrolü<br/>%10–15 · sağlanırsa"]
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
        MET["Metrikler<br/>macro-F1 · sınıf bazlı"] --> IST["Bootstrap %95 GA<br/>McNemar"] --> HATA["Hata analizi<br/>süre / maliyet<br/>kirlenme alt kümesi"]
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
    class KAP,UI,UZM dis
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

Her parti iki kişi tarafından bağımsız etiketlenir. İki etiketleyici aynı etiketi verdiyse bu etiket doğrudan referans etiket olur; farklıysa üçüncü kişi (hakem) gerekçeli nihai etiketi verir. Kappa eşiğin altında kalırsa kılavuz revize edilir ve ilgili bölüm yeniden etiketlenir. Uzman desteği sağlanırsa referans kümeden rastgele %10–15'lik bir alt küme ayrıca kontrol edilir.

```mermaid
flowchart TD
    A([Parti hazır<br/>pilot: 50–100 duyuru]) --> B[Roller atanır<br/>A, B etiketleyici, C hakem]
    B --> C1[A bağımsız etiketler<br/>etiket_A.csv]
    B --> C2[B bağımsız etiketler<br/>etiket_B.csv]
    C1 --> D[Cohen kappa hesaplanır]
    C2 --> D
    D --> E{kappa ≥ 0,70 ?}
    E -- Hayır --> F[Uyuşmazlıklar birlikte incelenir]
    F --> G[Kılavuz revize edilir<br/>sürüm numarası artar]
    G --> H[İlgili bölüm yeni parti<br/>olarak yeniden etiketlenir]
    H --> B
    E -- Evet --> S{A ve B aynı<br/>etiketi mi verdi?}
    S -- Evet --> U[Ortak etiket<br/>nihai etiket olur]
    S -- Hayır --> I[Hakem gerekçeli<br/>nihai etiketi verir<br/>hakem.csv]
    U --> J[Referans etiket]
    I --> J
    J --> K{Belirsiz olarak<br/>işaretli mi?}
    K -- Evet --> L[Belirsiz vaka olarak<br/>ayrıca raporlanır]
    K -- Hayır --> M([Referans veri kümesine eklenir])
    L --> M
    M -.-> X[Uzman kontrolü<br/>rastgele %10–15 alt küme<br/>uzman sağlanırsa]
    M --> N[Roller bir sonraki parti<br/>için döndürülür]
```

## 3. Kullanım durumu diyagramı

![Kullanım durumu diyagramı](diagramlar/06_kullanim_durumlari.png)

Kaynak: `diagramlar/06_kullanim_durumlari.dot` (Graphviz).

## 4. Sınıf diyagramı

Dört model aynı `Siniflandirici` arayüzünü uygular (zero-shot LLM'de `egit()` eğitim yapmaz; few-shot'ta örnekler yalnızca eğitim kümesinden seçilir). Böylece `Deney` ve `Degerlendirici` sınıfları hangi modelin çalıştığını bilmeden hepsini aynı şekilde eğitir, test eder ve karşılaştırır. Bu, deney protokolündeki "aynı koşullarda karşılaştırma" ilkesinin kod karşılığıdır.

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
        +bool tekrar_mi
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

    class HakemKarari {
        +str bildirim_id
        +str hakem
        +Sinif nihai_etiket
        +str gerekce
    }

    class EtiketPartisi {
        +str parti_adi
        +str kilavuz_surumu
        +kappa() float
        +uyusmazliklar() list~str~
        +nihai_etiketler() DataFrame
    }
    note for EtiketPartisi "nihai etiket = ortak etiket<br/>veya hakem kararı" 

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
    note for LLMSiniflandirici "zero-shot: egit() eğitim yapmaz<br/>few-shot: örnekleri yalnızca<br/>eğitim kümesinden seçer" 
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
        +kirlenme_alt_kumesi(Sonuc, date) float
    }

    KapToplayici ..> Duyuru : üretir
    Temizleyici ..> Duyuru : dönüştürür
    EtiketPartisi "1" *-- "2..*" Etiket
    EtiketPartisi "1" *-- "0..*" HakemKarari
    HakemKarari --> Sinif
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

    D->>D: Sonuc oluştur (tahminler, süre, maliyet)
    D->>G: macro_f1, sınıf bazlı, karışıklık matrisi
    G-->>D: metrikler
    D->>K: tarih, commit, model sürümü, istem, ayarlar, Sonuc
    A->>G: modeller arası karşılaştırma (tüm Sonuc'lar)
    G-->>A: bootstrap %95 GA, McNemar p-değeri
    A->>G: hata analizi + kirlenme alt kümesi (LLM kesme tarihi sonrası)
    G-->>A: sınıf / duyuru türü bazlı hatalar, alt küme sonuçları
```

## 6. Veri modeli

Veriler başlangıçta CSV / Parquet dosyalarında tutulur. Tablolar ve ilişkiler aşağıdaki gibidir; ileride SQLite'a geçilirse şema aynen kullanılabilir.

```mermaid
erDiagram
    DUYURU ||--o{ ETIKET : "etiketlenir"
    DUYURU ||--o{ HAKEM_KARARI : "uyuşmazlıkta"
    DUYURU ||--o| REFERANS_ETIKET : "nihai etiketi"
    DUYURU ||--o| UZMAN_KONTROLU : "alt kümedeyse"
    DUYURU ||--o| BOLME : "atanır"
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
        string bildirim_id PK,FK
        string parti_adi PK,FK
        string etiketleyici PK
        string etiket
        bool belirsiz
        string notlar
    }
    HAKEM_KARARI {
        string bildirim_id PK,FK
        string parti_adi PK,FK
        string nihai_etiket
        string gerekce
    }
    REFERANS_ETIKET {
        string bildirim_id PK,FK
        string nihai_etiket
        string kaynak "uzlasi / hakem"
        bool belirsiz
        string parti_adi FK
    }
    UZMAN_KONTROLU {
        string bildirim_id PK,FK
        string uzman_etiketi
        string notlar
    }
    BOLME {
        string bildirim_id PK,FK
        string kume "egitim / dogrulama / test"
    }
    DENEY {
        string deney_id PK
        string model_ailesi
        string model_surumu
        string istem_kosulu "zero-shot / few-shot / yok"
        date egitim_kesme_tarihi
        string commit
        int seed
        json ayarlar
        string donanim
        datetime tarih
    }
    TAHMIN {
        string deney_id PK,FK
        string bildirim_id PK,FK
        string tahmin
        text ham_cikti
        float sure_ms
        float maliyet
    }
```

- `ETIKET` tablosu her duyuru için en az iki satır içerir (iki etiketleyici); kılavuz revizyonu sonrası yeniden etiketlenen duyurular yeni partide tekrar yer alır.
- `HAKEM_KARARI` yalnızca iki etiketin farklı olduğu duyurular için oluşur.
- `REFERANS_ETIKET` her duyurunun modellerin eğitildiği ve test edildiği nihai etiketini tutar; `kaynak` alanı etiketin uzlaşıdan mı hakemden mi geldiğini gösterir.
- `UZMAN_KONTROLU` yalnızca uzman desteği sağlanırsa ve rastgele seçilen alt küme için doldurulur.
- `BOLME` bir kez oluşturulur ve dondurulur (bkz. [DENEY_PROTOKOLU.md](DENEY_PROTOKOLU.md)).
- `TAHMIN` her deney için test kümesindeki her duyuruya bir satır içerir; bootstrap ve McNemar bu tablo üzerinden hesaplanır. LLM'in ham yanıtı `ham_cikti` alanında saklanır.
- `DENEY.egitim_kesme_tarihi` LLM veri kirlenmesi analizinde, bu tarihten sonra yayınlanan test duyurularını ayırmak için kullanılır.

## Diyagramları güncellemek

Mermaid kaynağını değiştirdikten sonra PNG'yi yeniden üretmek için:

```bash
npx -p @mermaid-js/mermaid-cli mmdc -i docs/diagramlar/01_sistem_mimarisi.mmd -o docs/diagramlar/01_sistem_mimarisi.png -b white -s 2
dot -Tpng -Gdpi=170 docs/diagramlar/06_kullanim_durumlari.dot -o docs/diagramlar/06_kullanim_durumlari.png
```

Hızlı düzenleme için Mermaid kaynağını https://mermaid.live adresine yapıştırabilirsiniz.
