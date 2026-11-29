# Deney protokolü

Bu kurallar tüm modellerin adil ve tekrarlanabilir biçimde karşılaştırılması içindir. Değiştirilmesi gerekirse önce ekip ve danışmanla konuşulur, değişiklik bu dosyaya tarihiyle yazılır.

## 1. Veri bölmesi

- Duyurular **yayın zamanına göre** sıralanır: en eski ~%60 eğitim, sonraki ~%20 doğrulama, en yeni ~%20 test.
- Bölmeden önce birebir ve çok benzer duyurular ayıklanır.
- Test kümesinde her sınıftan en az ~30 örnek hedeflenir. Sağlanamazsa duyuru kategorileri gruplanır.
- Bölme bir kez oluşturulur, `split` sütunuyla kaydedilir ve **dondurulur**. Sonradan yeniden bölme yapılmaz.

## 2. Test kümesinin korunması

- Hiperparametre seçimi (öğrenme oranı, epoch, C değeri vb.) yalnızca **doğrulama** kümesiyle yapılır.
- LLM istemleri ve few-shot örnekleri yalnızca **eğitim/doğrulama** verisinden seçilir.
- Test kümesi, tüm istemler ve ayarlar sabitlendikten sonra **yalnızca bir kez** çalıştırılır.
- Test sonucuna bakıp modelde değişiklik yapılmaz.

## 3. Tekrarlanabilirlik

- Rastgele tohum (seed) tüm deneylerde sabit: `42`.
- Her deney için kaydedilir: tarih, kod sürümü (commit), model adı ve sürümü, hiperparametreler, istem metni (LLM), donanım.
- LLM için düşük sıcaklık (`temperature=0` veya en düşük değer) ve sabit çıktı biçimi (JSON) kullanılır.

## 4. Ölçütler

- Birincil: **macro-F1**
- İkincil: accuracy, sınıf bazlı precision / recall / F1, karışıklık matrisi
- Maliyet: örnek başına gecikme, toplam işleme süresi, donanım, (ücretli kullanımda) liste fiyatına göre tahmini maliyet

## 5. İstatistiksel karşılaştırma

- Aynı test örnekleri üzerinde **eşleştirilmiş bootstrap** ile macro-F1 farkı için %95 güven aralığı
- **McNemar testi** ile modellerin doğru/yanlış örüntülerinin karşılaştırılması
- Fark anlamlı çıkmasa da sonuç raporlanır.

## 6. LLM veri kirlenmesi

- Kullanılan her LLM'in eğitim kesme tarihi kaydedilir.
- Mümkünse bu tarihten sonra yayınlanan test duyurularından oluşan alt kümede ayrıca analiz yapılır.
