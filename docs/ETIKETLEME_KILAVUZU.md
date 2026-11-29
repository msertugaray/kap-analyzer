# Etiketleme kılavuzu

**Sürüm:** 0.3 (taslak, pilot öncesi) · **Tarih:** 29.11.2026

Bu kılavuz, KAP açıklamalarının olumlu / olumsuz / nötr olarak etiketlenmesinde tüm etiketleyicilerin aynı kararı verebilmesi için yazılmıştır. Pilot etiketleme (50–100 duyuru) sonrasında gerçek örneklerle güncellenecek ve danışman onayıyla 1.0 sürümüne geçecektir.

> 0.3 sürümünde ekip, önceki taslaktaki tüm açık soruları karara bağlamıştır (Bölüm 9). Kurallar pilot etiketlemede sınanacak; değişiklikler "Değişiklik kaydı" bölümüne yazılacaktır.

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

- Karar, açıklama metnine ve **eklerine** dayanır. Bildirimin tüm ekleri (PDF vb.) okunur.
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
2. Oran verilmişse eşikler:
   - hasılatın / aktiflerin / özkaynağın **%5 ve üzeri** → önemli
   - **%1'in altı** → genellikle önemsiz → `notr`
   - arası → bağlama göre karar ver; kararsızsan `belirsiz = 1`
3. Oran verilmemiş, yalnızca tutar varsa `endeks` alanını kaba gösterge olarak kullan: aynı tutar BIST 100 dışındaki bir şirket için BIST 30 şirketine göre çok daha önemlidir. Kararsızsan yönü olan etiketi ver ve `belirsiz = 1` işaretle.
4. Tutar ve oran hiç yoksa, gelişmenin niteliği belirleyicidir (örn. "üretim tamamen durmuştur" tutarsız da olsa önemlidir).

### K5 · Kesinlik

- **Gerçekleşmiş veya bağlayıcı** gelişmeler (imzalanan sözleşme, kesinleşen karar, ihale sonucu) yönüne göre etiketlenir.
- **Niyet / görüşme / değerlendirme aşaması** (niyet mektubu, bağlayıcı olmayan ön protokol, "görüşmelere başlanmıştır"): yön açıksa **yönlü etiket + `belirsiz = 1`**. Yönü belli olmayan bir inceleme ("seçenekler değerlendirilmektedir") ise `notr`.
- **Sonucu belli olmayan riskler** (örn. şirket aleyhine önemli dava açılması): **`olumsuz` + `belirsiz = 1`**.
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
| **Yeni iş ilişkisi / sözleşme / ihale** | Önemli sözleşme imzalanması, ihale kazanılması, sipariş alınması; mevcut sözleşmenin **önemli tutar artışıyla** yenilenmesi / uzatılması | Önemli sözleşmenin feshi / iptali, ihalenin kaybedilmesi veya iptali | Önemsiz büyüklükte iş (K4); sözleşmenin **aynı veya önemsiz farkla** yenilenmesi / uzatılması |
| **Yatırım / kapasite / tesis** | Yeni tesis, kapasite artışı, yatırım teşvik belgesi alınması, üretime başlama | Yatırımın iptali / ertelenmesi, tesis kapanışı, üretimin durması (yangın, kaza, grev, deprem) | Yatırımın beklenen ara adımı, yer seçimi gibi henüz sonucu olmayan bilgiler |
| **Sermaye artırımı / azaltımı** | Bedelsiz (iç kaynaklardan) sermaye artırımı; **istisna:** stratejik bir yatırımcının tahsisli bedelli artırımla ortak olması | Gerekçesi finansal sıkıntıya işaret eden bedelli artırım (özkaynak kaybı, borç ödeme / yeniden yapılandırma, işletme sermayesi açığı); TTK 376 kapsamında sermaye kaybı; geçmiş yıl zararlarına mahsup için sermaye azaltımı (eş zamanlı bedelli artırımla birlikte olsa da) | Diğer tüm bedelli artırımlar (büyüme yatırımı, amacı belirtilmemiş vb.); süreç adımları (SPK onayı, tescil, rüçhan tarihleri) |
| **Kâr payı** | Kâr payı dağıtım kararı veya önerisi (nakit ya da pay olarak) | Zarar nedeniyle dağıtılmaması | Zarar dışı gerekçeyle (yatırımların finansmanı vb.) veya gerekçesiz dağıtılmaması; ödeme tarihi / yöntemi gibi teknik bildirimler; önceden açıklanan kararın tekrarı |
| **Pay geri alım** | Şirketin kendi paylarını geri alması: program kararı, program kapsamında gerçekleştirilen alım bildirimleri | Programın süresi dolmadan **iptal edilmesi** | Süresi dolan programın sona ermesi; yönetici veya ortakların kendi pay alım-satımları (K2) |
| **Borçlanma aracı ihracı** (kredi kullanımı dahil) | **Önemli tutarda** (K4) kredi kullanımı veya tahvil / bono ihracı | Temerrüt, ödeyememe, yapılandırma ihtiyacı | Önemsiz tutarda veya rutin ihraç, ihraç tavanı başvurusu, kupon / itfa ödemeleri |
| **Dava / hukuki süreç / ceza** | Şirket lehine önemli karar, aleyhteki davanın / cezanın kaldırılması | Şirket aleyhine önemli karar veya idari para cezası; önemli tutarlı dava açılması (**+ `belirsiz = 1`**, K5) | Önemsiz tutarlı veya yalnızca usulle ilgili gelişmeler |
| **Birleşme / devralma / satış** | Önemli satın alma; iştirak, bağlı ortaklık veya varlık satışı (kâr / zarar belirtilmemişse de); bağlı ortaklık veya iştirake sermaye konulması | Metinde zararına ya da finansal sıkıntı nedeniyle zorunlu yapıldığı belirtilen satış; büyük bir iş kolunun kaybı | Hakim ortağın pay satışı / kontrolün el değiştirmesi (**+ `belirsiz = 1`**); grup içi yeniden yapılanma; süreç adımları |
| **Yönetim / personel değişikliği** | — | Metinde şirketteki bir sorunla açıkça ilişkilendirilen ayrılık | Rutin atama, istifa, yönetim kurulu değişikliği; üst düzey yöneticinin **gerekçe belirtilmeden** ani istifası |
| **Finansal sonuç / beklenti** | Kâr artışı, zarardan kâra geçiş, zararın azalması (**+ `belirsiz = 1`**, K6), beklentinin yukarı revizyonu | Zarar, kâr düşüşü, beklentinin aşağı revizyonu | Yalnızca açıklama tarihi bildirimi, kıyas içermeyen tablo |
| **Kredi derecelendirme** | Not artışı; not aynı kalıp görünümün pozitife çekilmesi | Not düşüşü; görünümün negatife çekilmesi; negatif izlemeye alma | Notun ve görünümün teyidi |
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
| 15 | "Sermayemizin tamamı iç kaynaklardan karşılanmak üzere 500 milyon TL'den 2 milyar TL'ye bedelsiz olarak artırılmasına karar verilmiştir." | `olumlu` | 0 | Tablo: sermaye artırımı (bedelsiz) |
| 16 | "Sermaye artırımının tamamı, sektörünün önde gelen uluslararası şirketlerinden Z'ye tahsis edilmek suretiyle bedelli olarak gerçekleştirilecektir." | `olumlu` | 0 | Tablo: sermaye artırımı (stratejik ortak istisnası) |
| 17 | "Şirketimizin %60 oranındaki hakim ortağı paylarının tamamını W Holding'e devretmiştir." | `notr` | 1 | Tablo: kontrol değişimi |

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

## 9. Ekip kararları

Taslak aşamasında açık kalan sorular ekip tarafından aşağıdaki gibi karara bağlanmıştır. Kararlar yukarıdaki kurallara ve tabloya işlenmiştir.

| Konu | Karar | Sürüm |
|---|---|---|
| Kâr payı dağıtımı | `olumlu` | 0.2 |
| Kâr payı dağıtılmaması | Zarar nedeniyle `olumsuz`; diğer gerekçelerle veya gerekçesiz `notr` | 0.3 |
| Pay geri alım | `olumlu`; süresi dolan programın bitişi `notr`, erken iptali `olumsuz` | 0.2 / 0.3 |
| Bedelli sermaye artırımı | İçeriğe göre `olumsuz` veya `notr`; tek istisna stratejik yatırımcıya tahsisli artırım (`olumlu`) | 0.2 / 0.3 |
| Bedelsiz sermaye artırımı | `olumlu` | 0.3 |
| Zarar mahsubu için sermaye azaltımı | `olumsuz` | 0.3 |
| Önem eşikleri (K4) | %1 altı önemsiz, %5 ve üzeri önemli, arası bağlama göre | 0.3 |
| Oran yoksa ölçek göstergesi | `endeks` alanı kaba gösterge olarak kullanılır | 0.3 |
| Niyet aşaması (K5) | Yönlü etiket + `belirsiz = 1` | 0.3 |
| Ekler | Tüm ekler okunur | 0.3 |
| Zararın azalması | `olumlu` + `belirsiz = 1` | 0.3 |
| Önemli dava açılması | `olumsuz` + `belirsiz = 1` | 0.3 |
| Gerekçesiz ani üst düzey istifa | `notr` | 0.3 |
| Önemli tutarda kredi / tahvil ihracı | `olumlu` | 0.3 |
| Kredi notu aynı, görünüm değişti | Görünümün yönüne göre | 0.3 |
| Önemli satın alma | `olumlu` | 0.3 |
| Varlık / iştirak satışı (kâr-zarar belirtilmemiş) | `olumlu` | 0.3 |
| Yatırım teşvik belgesi | `olumlu` | 0.3 |
| Hakim ortağın çıkışı / kontrol değişimi | `notr` + `belirsiz = 1` | 0.3 |
| Sözleşmenin yenilenmesi / uzatılması | Önemli tutar artışıyla `olumlu`, aynı tutarla `notr` | 0.3 |
| Bağlı ortaklık / iştirake sermaye konulması | `olumlu` | 0.3 |

## Değişiklik kaydı

| Sürüm | Tarih | Değişiklik |
|---|---|---|
| 0.1 | 29.11.2026 | İlk taslak; öneri belgesindeki etiket tanımları temel alındı |
| 0.2 | 29.11.2026 | Ekip kararları: kâr payı dağıtımı `olumlu`; pay geri alım `olumlu`; bedelli sermaye artırımı içeriğe göre `olumsuz` veya `notr` (hiçbir durumda `olumlu` değil). Örnek 11–14 eklendi. |
| 0.3 | 29.11.2026 | Ekibe sorulan 20 karar sorusu yanıtlandı; tüm açık sorular karara bağlandı (Bölüm 9); karar tablosu güncellendi, örnek 15–17 eklendi, tüm ekler okunur kuralı eklendi |
