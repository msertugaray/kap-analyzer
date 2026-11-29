import pandas as pd
import pytest
from sklearn.metrics import cohen_kappa_score

from kap_analyzer.araclar.kappa import birlestir, referans_uret, uyum_raporu


def df(etiketler, belirsiz=None):
    n = len(etiketler)
    return pd.DataFrame({"bildirim_id": [str(i) for i in range(n)], "etiket": etiketler,
                         "belirsiz": belirsiz or ["0"] * n, "dayanak": [""] * n, "not": [""] * n})


def test_tam_uyum():
    e = ["olumlu", "olumsuz", "notr"] * 5
    m, h = birlestir(df(e), df(e))
    assert h == []
    r = uyum_raporu(m)
    assert r["kappa"] == 1.0 and r["gozlenen_uyum"] == 1.0 and len(r["uyusmazlik"]) == 0


def test_kappa_sklearn_ile_ayni():
    a = ["olumlu", "olumlu", "notr", "olumsuz", "notr", "notr", "olumlu", "olumsuz"]
    b = ["olumlu", "notr", "notr", "olumsuz", "notr", "olumlu", "olumlu", "notr"]
    m, _ = birlestir(df(a), df(b))
    r = uyum_raporu(m)
    assert r["kappa"] == pytest.approx(cohen_kappa_score(a, b), abs=1e-3)
    assert len(r["uyusmazlik"]) == 3
    lo, hi = r["kappa_ga95"]
    assert lo <= r["kappa"] <= hi


def test_eksik_ve_gecersiz_etiket():
    _, h = birlestir(df(["olumlu", "", "iyi"]), df(["olumlu", "notr", "notr"]))
    assert any("etiketlenmemiş" in x for x in h)
    assert any("geçersiz" in x for x in h)


def test_referans():
    a, b = df(["olumlu", "notr", "olumsuz"]), df(["olumlu", "olumlu", "olumsuz"], ["0", "1", "0"])
    m, _ = birlestir(a, b)
    hakem = pd.DataFrame({"bildirim_id": ["1"], "nihai_etiket": ["notr"]})
    ref, h = referans_uret(m, hakem)
    assert h == []
    assert ref.set_index("bildirim_id").loc["1", "kaynak"] == "hakem"
    assert ref.set_index("bildirim_id").loc["1", "belirsiz"] == 1
    _, h2 = referans_uret(m, hakem.iloc[0:0])
    assert h2
