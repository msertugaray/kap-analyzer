# Pilot etiketleme süreci

İP1 pilotunda 50 duyuru iki kişi tarafından bağımsız etiketlenir, uyum Cohen kappa ile ölçülür ve uyuşmazlıklar hakem tarafından çözülür.

| Rol | Pilot |
|---|---|
| Etiketleyici A | Sertuğ |
| Etiketleyici B | Claude (LLM; karşılaştırılan modeller arasında değil) |
| Hakem | Alper |

> **Yöntem notu (30.11.2026):** Pilotta ikinci insan etiketleyici bulunamadığı için Etiketleyici B olarak bir LLM (Anthropic Claude) kullanılmıştır. Claude, çalışmada karşılaştırılan modeller (TF-IDF tabanlı modeller, BERTurk, ChatGPT) arasında yer almaz. Claude'un etiketleri Etiketleyici A etiketlemeyi tamamlayana kadar A'ya gösterilmemiştir. Bu nedenle pilot kappa değeri insan–LLM uyumunu ölçer. Olası sınırlılık: LLM'lerin hataları birbirine benzeyebileceğinden, referans etiketlerin bir kısmının LLM kaynaklı olması karşılaştırılan LLM'i görece avantajlı gösterebilir. Ana etiketleme aşamasında (İP2) iki insan etiketleyici planlanmaktadır. Bu tasarım değişikliği danışmana bildirilecektir.

## 1. Etiketleme dosyalarını üret (koordinatör)

```bash
python -m kap_analyzer.araclar.etiket_paketi data/raw/pilot/duyurular_pilot.csv \
    --parti pilot --etiketleyici Sertug --etiketleyici Claude -o data/labels/pilot
```

Her etiketleyici için `etiket_<isim>.xlsx` oluşur:

- Duyurular her kişiye farklı, sabit bir rastgele sırayla gelir (sıra etkisini azaltmak için).
- Şirket adı gösterilmez; kılavuz K1 gereği yalnızca metne bakılır. Ölçek için `endeks` sütunu vardır.
- `etiket`, `belirsiz`, `dayanak` açılır liste; `not` serbest metin. İlk sayfada kılavuz özeti ve ilerleme sayacı bulunur.
- Ekli bildirimlerde konu sütununda "(ekli — url'den aç)" yazar; ek KAP'ta açılarak okunur.

> Dosyalar KAP metni içerir; GitHub'a yüklenmez, özel kanaldan gönderilir.

## 2. Etiketle (etiketleyiciler)

- [ETIKETLEME_KILAVUZU.md](ETIKETLEME_KILAVUZU.md) açık olsun.
- **Bağımsız çalış.** Kappa hesaplanana kadar diğer etiketleyiciyle konuşma, dosyasına bakma.
- Tahmini süre 1,5–2 saat. Bitince dosyayı koordinatöre gönder.

## 3. Uyumu ölç ve hakem dosyasını üret (koordinatör)

```bash
python -m kap_analyzer.araclar.kappa uyum data/labels/pilot/etiket_sertug.xlsx data/labels/pilot/etiket_claude.xlsx \
    --duyurular data/raw/pilot/duyurular_pilot.csv --hakem-dosyasi data/labels/pilot/hakem.xlsx
```

Çıktı: gözlenen uyum, Cohen kappa ve %95 bootstrap güven aralığı, karışıklık matrisi, sınıf bazlı ve konu grubuna göre uyum. Script önce dosyaları kontrol eder (eksik / geçersiz etiket, farklı duyuru kümeleri).

**Kappa < 0,70 ise:** uyuşmazlıklar ekipçe incelenir, kılavuz revize edilir (sürüm artar) ve ilgili bölüm yeni parti olarak yeniden etiketlenir.

## 4. Hakemlik (hakem)

`hakem.xlsx` yalnızca iki etiketin farklı olduğu duyuruları içerir. Hakem önce metni okur, sonra iki etiketi ve gerekçeleri inceler; `nihai_etiket` ve `gerekce` sütunlarını doldurur. Kılavuzun cevap vermediği durumlar gerekçeye **"kılavuz eksik"** diye yazılır.

## 5. Referans etiketleri üret (koordinatör)

```bash
python -m kap_analyzer.araclar.kappa referans data/labels/pilot/etiket_sertug.xlsx data/labels/pilot/etiket_claude.xlsx \
    data/labels/pilot/hakem.xlsx -o data/labels/pilot/referans.csv
```

`referans.csv`: `bildirim_id, nihai_etiket, kaynak (uzlasi / hakem), belirsiz`.

## 6. Kılavuzu güncelle

Pilotta tartışılan zor vakalar kılavuza kural olarak eklenir. Örnek olarak pilot setindeki duyurular **kullanılmaz** (sonraki etiketleyicilere cevabı göstermiş olur); gerekirse pilot dışından seçilir.
