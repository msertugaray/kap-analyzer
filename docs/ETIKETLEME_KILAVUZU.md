# Etiketleme kılavuzu

**Sürüm:** 0.2 (taslak, pilot öncesi) · **Tarih:** 29.11.2026

Bu kılavuz, KAP açıklamalarının olumlu / olumsuz / nötr olarak etiketlenmesinde tüm etiketleyicilerin aynı kararı verebilmesi için yazılmıştır. Pilot etiketleme (50–100 duyuru) sonrasında gerçek örneklerle güncellenecek ve danışman onayıyla 1.0 sürümüne geçecektir.

> Kılavuzdaki **[ÖNERİ]** işaretli kurallar pilotta sınanacak geçici kararlardır. Pilotta tartışılıp kesinleştirilecek, sonucu "Değişiklik kaydı" bölümüne yazılacaktır.

---

## 1. Görev

Her KAP açıklaması için şu soru yanıtlanır:

> **Bu açıklamanın içeriği, şirketin faaliyet ve finansal görünümü açısından potansiyel olarak olumlu mu, olumsuz mu, yoksa açık bir yön taşımıyor mu?**

Etiketin ne **olmadığı** da önemlidir:

- **Fiyat tahmini değildir.** Açıklamadan sonra hisse fiyatının ne yaptığı etiketi belirlemez. Fiyat grafiğine bakılmaz.
- **Yatırım tavsiyesi değildir.** "Bu hisse alınır mı?" sorusu sorulmaz.
- **Dilin tonu değildir.** KAP metinleri kurumsal ve duygusuz yazılır; "memnuniyetle duyururuz" gibi ifadeler etiketi belirlemez, içerik belirler.

## 2. Etiketler

| Etiket | Tanım | Kısa test |
|---|---|---|
| `olumlu` | Şirketin faaliyetlerine veya finansal durumuna **potansiyel katkı** sağlayan gelişme | Şirketin geliri, kârlılığı, varlıkları, rekabet gücü veya finansal sağlamlığı bu gelişmeyle **artar mı**? |
| `olumsuz` | Şirket için **potansiyel zarar, kayıp veya risk** oluşturan gelişme | Bunlar **azalır** ya da yeni bir **risk / yükümlülük** doğar mı? |
| `notr` | Açık bir yön taşımayan, rutin / idari nitelikte olan veya yön belirlemek için **yeterli bağlam sunmayan** bildirim | Yukarıdaki iki soruya da metinden makul bir "evet" çıkmıyor mu? |

Ek olarak her duyuru için **`belirsiz`** bayrağı vardır (bkz. Bölüm 6). Bu ayrı bir etiket değildir; etiket yine verilir.

## 3. Temel kurallar

Kurallar sırayla uygulanır. Bir kural kararı belirliyorsa sonrakilere geçilmez.

### K1 · Yalnızca açıklamanın kendisine bak

- Karar, açıklama metnine (ve varsa ekine) dayanır.
- İnternetten şirket araştırılmaz, haberlere ve fiyat grafiğine bakılmaz, açıklamadan sonra ne olduğu dikkate alınmaz.
- **İzin verilen tek dış bilgi:** veri dosyasındaki `endeks` alanı (şirketin kaba ölçeği). Bkz. K4.

### K2 · Rutin ve idari bildirimler nötrdür

Şu bildirimler, içlerinde açık bir finansal gelişme yoksa **`notr`** olur:

- Genel kurul çağrısı, toplantı sonucu (içinde kâr payı vb. karar yoksa), tescil, esas sözleşme tadili
- Bağımsız denetçi seçimi, komite oluşumu, imza yetkilisi, adres / iletişim değişikliği
- Yatırımcı sunumu, finansal takvim, faaliyet raporu yayımlandı bildirimi
- Daha önce duyurulmuş bir işlemin **beklenen** süreç adımı (SPK onayı, tescil, tarih belirlenmesi)
- Yönetici / ortak pay alım-satım bildirimleri

### K3 · Yön var mı?

Açıklama şirket için açıkça iyi ya da kötü bir sonuç bildiriyor mu? Konu grubuna göre tipik yönler Bölüm 4'teki tablodadır. Yön yoksa → `notr`.

### K4 · Önem (ölçek) yeterli mi?

Yönü olan bir gelişmenin şirket için **anlamlı büyüklükte** olması gerekir. Önemsiz büyüklükteki gelişmeler `notr` olur.

1. Metin büyüklüğü şirket ölçeğiyle ilişkilendiriyorsa (örn. "son yıllık hasılatımızın %8'ine karşılık gelmektedir") bunu kullan.
2. **[ÖNERİ]** Oran verilmişse kaba eşikler:
   - hasılatın / aktiflerin / özkaynağın **%5 ve üzeri** → önemli
   - **%1'in altı** → genellikle önemsiz → `notr`
   - arası → bağlama göre karar ver; kararsızsan `belirsiz = 1`
3. Oran verilmemiş, yalnızca tutar varsa `endeks` alanını kaba gösterge olarak kullan: aynı tutar BIST 100 dışındaki bir şirket için BIST 30 şirketine göre çok daha önemlidir. Kararsızsan yönü olan etiketi ver ve `belirsiz = 1` işaretle.
4. Tutar ve oran hiç yoksa, gelişmenin niteliği belirleyicidir (örn. "üretim tamamen durmuştur" tutarsız da olsa önemlidir).

### K5 · Kesinlik

- **Gerçekleşmiş veya bağlayıcı** gelişmeler (imzalanan sözleşme, kesinleşen karar, ihale sonucu) yönüne göre etiketlenir.
- **Niyet / görüşme / değerlendirme aşaması** (niyet mektubu, ön protokol, "görüşmelere başlanmıştır", "değerlendirilmektedir"): **[ÖNERİ]** yön açıksa yönlü etiket + `belirsiz = 1`; sonucu belirsiz bir inceleme ise `notr`.
- **İptal, fesih, erteleme, reddedilme**: daha önce olumlu olan bir gelişmenin bozulması → `olumsuz`.

### K6 · Karışık haberler

Aynı açıklamada hem olumlu hem olumsuz unsur varsa **net etkiye** bak (örn. "zarar azaldı ama hâlâ zarar var" → önceki duruma göre iyileşme mi kötüleşme mi?). Net etki belirlenemiyorsa `notr` + `belirsiz = 1`.

### K7 · Düzeltme ve güncelleme bildirimleri

- Yalnızca yazım / tarih / teknik düzeltme → `notr`
- Önceki bildirimin **içeriğini değiştiriyorsa** (tutar arttı / azaldı, şart değişti) → değişikliğin yönüne göre etiketle.

### K8 · Basın haberleri ve söylentilere açıklama

- "Basında çıkan haber doğru değildir / şirketimizin bilgisi yoktur" → `notr` (yeni bilgi yok)
- Haberi **doğrulayan** açıklama → doğrulanan gelişmenin yönüne göre etiketle.

## 4. Konu grubuna göre karar tablosu

Tablo tipik durumları gösterir; her açıklama yine K1–K8 ile değerlendirilir.

| Konu grubu | `olumlu` | `olumsuz` | `notr` |
|---|---|---|---|
| **Yeni iş ilişkisi / sözleşme / ihale** | Önemli sözleşme imzalanması, ihale kazanılması, sipariş alınması | Önemli sözleşmenin feshi / iptali, ihalenin kaybedilmesi veya iptali | Önemsiz büyüklükte iş (K4), mevcut sözleşmenin rutin uzatılması |
| **Yatırım / kapasite / tesis** | Yeni tesis, kapasite artışı, yatırım teşvik belgesi, üretime başlama | Yatırımın iptali / ertelenmesi, tesis kapanışı, üretimin durması (yangın, kaza, grev, deprem) | Yatırımın beklenen ara adımı, yer seçimi gibi henüz sonucu olmayan bilgiler |
| **Sermaye artırımı / azaltımı** | — (bedelli artırım hiçbir durumda `olumlu` etiketlenmez) | Bedelli artırımın gerekçesi finansal sıkıntıya işaret ediyorsa: özkaynak kaybı, borç ödeme / yeniden yapılandırma zorunluluğu, işletme sermayesi açığı, TTK 376 kapsamında sermaye kaybı | Gerekçesi finansal sıkıntı olmayan bedelli artırım (büyüme yatırımı, amacı belirtilmemiş vb.); **[ÖNERİ]** bedelsiz (iç kaynaklardan) artırım; süreç adımları |
| **Kâr payı** | Kâr payı dağıtım kararı veya önerisi (nakit ya da pay olarak) | Zarar nedeniyle dağıtılmaması | Ödeme tarihi / yöntemi gibi teknik bildirimler; önceden açıklanan kararın tekrarı |
| **Pay geri alım** | Şirketin kendi paylarını geri alması: program kararı, program kapsamında gerçekleştirilen alım bildirimleri | — | Yönetici veya ortakların kendi pay alım-satımları (K2) |
| **Borçlanma aracı ihracı** | Uygun koşullu önemli finansman sağlanması **[ÖNERİ]** | Temerrüt, ödeyememe, yapılandırma ihtiyacı | İhraç tavanı başvurusu, rutin ihraç, kupon / itfa ödemeleri |
| **Dava / hukuki süreç / ceza** | Şirket lehine önemli karar, aleyhteki davanın / cezanın kaldırılması | Şirket aleyhine önemli dava, idari para cezası, olumsuz karar | Önemsiz tutarlı veya yalnızca usulle ilgili gelişmeler; sonucu belirsiz dava açılması **[ÖNERİ]** |
| **Birleşme / devralma / satış** | Faaliyeti büyüten satın alma; değerinin üzerinde / kârlı varlık satışı | Zararına veya zorunlu varlık satışı; büyük bir iş kolunun kaybı | Grup içi yeniden yapılanma, süreç adımları |
| **Yönetim / personel değişikliği** | — | **[ÖNERİ]** Şirketteki bir sorunla ilişkilendirilen ani üst düzey ayrılık | Rutin atama, istifa, yönetim kurulu değişikliği |
| **Finansal sonuç / beklenti** | Kâr artışı, zarardan kâra geçiş, beklentinin yukarı revizyonu | Zarar, kâr düşüşü, beklentinin aşağı revizyonu | Yalnızca açıklama tarihi bildirimi, kıyas içermeyen tablo |
| **Kredi derecelendirme** | Not veya görünüm artışı | Not veya görünüm düşüşü, izlemeye alma (negatif) | Notun ve görünümün teyidi |
| **Rutin / idari bildirim** | — | — | K2'deki bildirimler |
| **Diğer** | Ruhsat / lisans / patent alınması, sigorta tazminatı, devlet desteği | Ruhsat / lisans iptali, faaliyet durdurma kararı, siber saldırı, önemli hasar | Diğer bilgilendirmeler |

## 5. Örnekler

Aşağıdaki örnekler **kurgusaldır** ve yalnızca kuralları göstermek içindir. Pilot sonrasında gerçek KAP açıklamalarından seçilen örneklerle değiştirilecektir.

| # | Kısa metin (kurgusal) | Etiket | `belirsiz` | Dayanak |
|---|---|---|---|---|
| 1 | "Şirketimiz ile X Belediyesi arasında 450 milyon TL tutarlı yapım sözleşmesi imzalanmıştır. Tutar son yıllık hasılatımızın %22'sine karşılık gelmektedir." | `olumlu` | 0 | Tablo: yeni iş, K4 (%22) |
| 2 | Aynı metin, tutar "son yıllık hasılatımızın %0,4'üne karşılık gelmektedir." | `notr` | 0 | K4 (%1 altı) |
| 3 | "Fabrikamızda çıkan yangın nedeniyle üretim faaliyetlerimiz geçici olarak durdurulmuştur. Hasarın tespiti için çalışmalar sürmektedir." | `olumsuz` | 0 | Tablo: tesis, K4 madde 4 |
| 4 | "Olağan genel kurul toplantımız 15.04.2026 tarihinde yapılacaktır." | `notr` | 0 | K2 |
| 5 | "Basında yer alan şirketimizin satışa çıkarıldığına ilişkin haberler gerçeği yansıtmamaktadır." | `notr` | 0 | K8 |
| 6 | "Şirketimiz aleyhine 30 milyon TL tazminat davası açılmıştır. Hukuki süreç takip edilecektir." (şirket BIST 100 dışında, oran yok) | `olumsuz` | 1 | Tablo: dava, K4 madde 3 |
| 7 | "Y şirketi ile ortak yatırım konusunda görüşmelere başlanmıştır. Herhangi bir bağlayıcı anlaşma bulunmamaktadır." | `olumlu` | 1 | K5 (niyet aşaması) |
| 8 | "Daha önce duyurduğumuz 200 milyon USD tutarlı ihracat sözleşmesi karşı tarafça feshedilmiştir." | `olumsuz` | 0 | K5 (fesih) |
| 9 | "Kredi derecelendirme kuruluşu şirketimizin notunu AA olarak teyit etmiş, görünümünü durağan olarak belirlemiştir." | `notr` | 0 | Tablo: derecelendirme (teyit) |
| 10 | "2025 yılı net dönem zararımız bir önceki yıla göre %40 azalarak 120 milyon TL olmuştur." | `olumlu` | 1 | K6 (net iyileşme, ama hâlâ zarar) |
| 11 | "Yönetim kurulumuz 2025 yılı kârından pay başına 2,50 TL nakit kâr payı dağıtılmasını genel kurula önermiştir." | `olumlu` | 0 | Tablo: kâr payı |
| 12 | "Pay geri alım programı kapsamında 27.11.2026 tarihinde ortalama 41,20 TL fiyatla 150.000 adet pay geri alınmıştır." | `olumlu` | 0 | Tablo: pay geri alım |
| 13 | "Şirketimizin 1 milyar TL olan sermayesinin 3 milyar TL'ye bedelli olarak artırılmasına karar verilmiştir. Elde edilecek fon yeni üretim hattı yatırımında kullanılacaktır." | `notr` | 0 | Tablo: sermaye artırımı (gerekçe finansal sıkıntı değil) |
| 14 | "Kısa vadeli banka borçlarımızın ödenmesi ve özkaynaklarımızın güçlendirilmesi amacıyla sermayemizin bedelli olarak artırılmasına karar verilmiştir." | `olumsuz` | 0 | Tablo: sermaye artırımı (borç ödeme gerekçesi) |

## 6. `belirsiz` bayrağı

`belirsiz = 1` şu durumlarda işaretlenir:

- Etiketi verdin ama kuralların biri net karar vermedi (K4 arası bölge, K5 niyet aşaması, K6 karışık haber)
- Metin eksik, kesik veya ek olmadan anlaşılmıyor
- Kılavuzda karşılığı olmayan yeni bir durum

Belirsiz işaretlenen duyurular silinmez; ayrıca raporlanır ve kılavuzun güncellenmesinde kullanılır. **Pilotta belirsiz oranının %15'i geçmesi**, kılavuzun bir konuda yetersiz olduğunun işaretidir.

## 7. Etiketleme süreci

1. Kendi etiket dosyanı aç: `data/labels/<parti>/etiket_<isim>.csv` (bkz. [CALISMA_KURALLARI.md](CALISMA_KURALLARI.md)).
2. Her duyuru için şu sütunları doldur:

   | Sütun | Değer |
   |---|---|
   | `bildirim_id` | Duyurunun numarası |
   | `etiket` | `olumlu` / `olumsuz` / `notr` |
   | `belirsiz` | `0` / `1` |
   | `dayanak` | Kararı veren kural veya tablo satırı (örn. `K4`, `K2`, `tablo:dava`) |
   | `not` | Kısa gerekçe; belirsizse neden |

3. **Bağımsız çalış:** diğer etiketleyiciyle konuşma, dosyasına bakma, ortak karar verme. Kappa hesaplanana kadar uyuşmazlıklar tartışılmaz.
4. Duyuruları dosyadaki sırayla etiketle; geri dönüp değiştirmek serbest, ama tüm parti bittikten sonra değil.
5. Yorulduğunda ara ver. Tahmini süre: duyuru başına 1–3 dakika, 50 duyuru için yaklaşık 1,5–2 saat.

## 8. Hakem kuralları

- Hakem yalnızca iki etiketleyicinin **farklı etiket** verdiği duyuruları değerlendirir.
- Hakem önce duyuruyu kendisi okur, sonra iki etiketi ve gerekçeleri inceler.
- Nihai etiket, iki etiketten biri olmak zorunda değildir.
- `gerekce` sütununa hangi kurala dayanıldığı yazılır. Kılavuzun cevap vermediği durumlar **"kılavuz eksik"** diye işaretlenir ve bir sonraki sürümde ele alınır.

## 9. Pilotta karara bağlanacak sorular

1. ~~Kâr payı~~ → **karara bağlandı (v0.2):** dağıtım kararı / önerisi `olumlu`.
2. **Sermaye artırımı:** bedelli artırım → **karara bağlandı (v0.2):** içeriğe göre `olumsuz` veya `notr`. **Açık:** bedelsiz artırım `notr` mu?
3. ~~Pay geri alım~~ → **karara bağlandı (v0.2):** `olumlu`.
4. **K4 eşikleri:** %1 ve %5 sınırları pilot örneklerinde makul sonuç veriyor mu?
5. **Niyet aşaması (K5):** yönlü etiket + belirsiz mi, yoksa doğrudan `notr` mu?
6. **Ekler:** asıl bilginin yalnızca ekte olduğu durumlarda ek okunmalı mı? (Öneri: evet, kısa ekler okunur; uzun finansal tablolar okunmaz.)
7. `endeks` alanının ölçek göstergesi olarak kullanılması etiketleyicileri yanlı kılıyor mu?

## Değişiklik kaydı

| Sürüm | Tarih | Değişiklik |
|---|---|---|
| 0.1 | 29.11.2026 | İlk taslak; öneri belgesindeki etiket tanımları temel alındı |
| 0.2 | 29.11.2026 | Ekip kararları: kâr payı dağıtımı `olumlu`; pay geri alım `olumlu`; bedelli sermaye artırımı içeriğe göre `olumsuz` veya `notr` (hiçbir durumda `olumlu` değil). Örnek 11–14 eklendi. |
