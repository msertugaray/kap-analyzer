from datetime import date, time

import pandas as pd

from kap_analyzer.araclar.veri_kontrol import SUTUNLAR, kontrol_et


def satir(**kw):
    r = dict(
        bildirim_id="1500001", url="https://www.kap.org.tr/tr/Bildirim/1500001",
        sirket_kodu="thyao", sirket_adi="Türk Hava Yolları A.O.", endeks="BIST 30",
        yayin_tarihi=date(2026, 1, 5), yayin_saati=time(18, 30),
        bildirim_tipi="Özel Durum Açıklaması", konu="Yeni İş İlişkisi",
        konu_grubu="Yeni iş ilişkisi / sözleşme / ihale", baslik=None,
        metin="Şirketimiz ile ... arasında tedarik sözleşmesi imzalanmıştır. " * 3,
        ek_var_mi="Hayır", ek_dosya_adi=None, duzeltme_mi="Hayır", kisisel_veri="Hayır",
        toplayan="Alper", toplama_tarihi=date(2026, 11, 29), notlar=None,
    )
    r.update(kw)
    return r


def test_gecerli_satir():
    h, u, out = kontrol_et(pd.DataFrame([satir()], columns=SUTUNLAR))
    assert h == []
    assert out.loc[0, "sirket_kodu"] == "THYAO"
    assert out.loc[0, "yayin_zamani"] == "2026-01-05 18:30"
    assert out.loc[0, "seans_disi"] == "Evet"


def test_hatalar_yakalanir():
    df = pd.DataFrame([
        satir(),
        satir(url="https://www.kap.org.tr/tr/Bildirim/999"),       # url-id uyuşmazlığı + tekrar id
        satir(bildirim_id="1500003", url="https://www.kap.org.tr/tr/Bildirim/1500003",
              metin=None, endeks="BIST50"),                          # boş metin, geçersiz endeks
    ], columns=SUTUNLAR)
    h, u, _ = kontrol_et(df)
    metin = "\n".join(h)
    assert "url'deki numara" in metin
    assert "birden fazla satırda" in metin
    assert "'metin' boş" in metin
    assert "'endeks' geçersiz" in metin


def test_uyarilar():
    df = pd.DataFrame([satir(metin="Kısa metin", notlar="bence olumlu haber")], columns=SUTUNLAR)
    _, u, _ = kontrol_et(df)
    assert any("çok kısa" in x for x in u)
    assert any("etiket yorumu" in x for x in u)
