"""Pilot veri toplama dosyasını kontrol eder ve CSV'ye çevirir.

Excel şablonunu (Duyurular sayfası) veya aynı sütunlara sahip bir CSV'yi okur,
hataları ve uyarıları raporlar, hata yoksa UTF-8 CSV olarak kaydeder.

Kullanım:
    python -m kap_analyzer.araclar.veri_kontrol GIRDI.xlsx [-o data/raw/pilot/duyurular_pilot.csv]
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, time
from pathlib import Path

import pandas as pd

SUTUNLAR = [
    "bildirim_id", "url", "sirket_kodu", "sirket_adi", "endeks", "yayin_tarihi",
    "yayin_saati", "bildirim_tipi", "konu", "konu_grubu", "baslik", "metin",
    "ek_var_mi", "ek_dosya_adi", "duzeltme_mi", "kisisel_veri", "toplayan",
    "toplama_tarihi", "notlar",
]
ISTEGE_BAGLI = {"baslik", "ek_dosya_adi", "notlar"}
ZORUNLU = [s for s in SUTUNLAR if s not in ISTEGE_BAGLI]

ENDEKS = {"BIST 30", "BIST 100 (BIST 30 dışı)", "BIST 100 dışı"}
TIP = {"Özel Durum Açıklaması", "Diğer"}
KONU_GRUBU = {
    "Yeni iş ilişkisi / sözleşme / ihale", "Yatırım / kapasite / tesis",
    "Sermaye artırımı / azaltımı", "Kâr payı", "Pay geri alım",
    "Borçlanma aracı ihracı", "Dava / hukuki süreç / ceza",
    "Birleşme / devralma / satış", "Yönetim / personel değişikliği",
    "Finansal sonuç / beklenti", "Kredi derecelendirme",
    "Rutin / idari bildirim", "Diğer",
}
EVET_HAYIR = {"Evet", "Hayır"}

URL_DESENI = re.compile(r"^https?://(www\.)?kap\.org\.tr/(tr|en)/Bildirim/(\d+)/?$")
KISISEL_VERI_DESENLERI = {
    "T.C. kimlik no benzeri 11 haneli sayı": re.compile(r"\b[1-9]\d{10}\b"),
    "telefon numarası": re.compile(r"(\+90|0)\s?\(?5\d{2}\)?\s?\d{3}\s?\d{2}\s?\d{2}"),
    "e-posta adresi": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
}


def oku(yol: Path) -> pd.DataFrame:
    if yol.suffix.lower() in {".xlsx", ".xlsm"}:
        df = pd.read_excel(yol, sheet_name="Duyurular", dtype=object)
    else:
        df = pd.read_csv(yol, dtype=str, keep_default_na=False)
    df.columns = [str(c).strip() for c in df.columns]
    eksik = [s for s in SUTUNLAR if s not in df.columns]
    if eksik:
        sys.exit(f"HATA: dosyada şu sütunlar yok: {', '.join(eksik)}")
    df = df[SUTUNLAR]
    # boş satırları ve ÖRNEK satırını at
    df = df[df["bildirim_id"].notna() & (df["bildirim_id"].astype(str).str.strip() != "")]
    df = df[~df["bildirim_id"].astype(str).str.upper().str.startswith(("ÖRNEK", "ORNEK"))]
    return df.reset_index(drop=True)


def _tarih(v) -> date | None:
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = str(v).strip()
    for f in ("%d.%m.%Y", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def _saat(v) -> time | None:
    if isinstance(v, time):
        return v
    if isinstance(v, datetime):
        return v.time()
    s = str(v).strip()
    for f in ("%H:%M", "%H:%M:%S", "%H.%M"):
        try:
            return datetime.strptime(s, f).time()
        except ValueError:
            pass
    return None


def _bos(v) -> bool:
    return v is None or (isinstance(v, float) and pd.isna(v)) or str(v).strip() == ""


def kontrol_et(df: pd.DataFrame) -> tuple[list[str], list[str], pd.DataFrame]:
    hatalar: list[str] = []
    uyarilar: list[str] = []
    temiz = []

    for i, r in df.iterrows():
        satir = i + 3  # Excel'deki satır numarası (1 başlık, 2 örnek)
        etiket = f"Satır {satir} ({r['bildirim_id']})"
        k = {c: (None if _bos(r[c]) else r[c]) for c in SUTUNLAR}

        for c in ZORUNLU:
            if k[c] is None:
                hatalar.append(f"{etiket}: '{c}' boş")

        bid = str(k["bildirim_id"]).strip()
        if bid.endswith(".0"):
            bid = bid[:-2]
        if not bid.isdigit():
            hatalar.append(f"{etiket}: bildirim_id yalnızca rakam olmalı")
        k["bildirim_id"] = bid

        if k["url"]:
            m = URL_DESENI.match(str(k["url"]).strip())
            if not m:
                uyarilar.append(f"{etiket}: url beklenen KAP biçiminde değil (kap.org.tr/tr/Bildirim/NNN)")
            elif m.group(3) != bid:
                hatalar.append(f"{etiket}: url'deki numara ({m.group(3)}) bildirim_id ile aynı değil")

        if k["sirket_kodu"]:
            kod = str(k["sirket_kodu"]).strip().upper()
            if not re.fullmatch(r"[A-Z0-9]{3,6}", kod):
                uyarilar.append(f"{etiket}: sirket_kodu alışılmadık görünüyor ({kod})")
            k["sirket_kodu"] = kod

        for c, izinli in (("endeks", ENDEKS), ("bildirim_tipi", TIP), ("konu_grubu", KONU_GRUBU),
                          ("ek_var_mi", EVET_HAYIR), ("duzeltme_mi", EVET_HAYIR), ("kisisel_veri", EVET_HAYIR)):
            if k[c] is not None and str(k[c]).strip() not in izinli:
                hatalar.append(f"{etiket}: '{c}' geçersiz değer: {k[c]!r}")

        t = _tarih(k["yayin_tarihi"]) if k["yayin_tarihi"] is not None else None
        s = _saat(k["yayin_saati"]) if k["yayin_saati"] is not None else None
        if k["yayin_tarihi"] is not None and t is None:
            hatalar.append(f"{etiket}: yayin_tarihi okunamadı ({k['yayin_tarihi']!r}), GG.AA.YYYY kullan")
        if k["yayin_saati"] is not None and s is None:
            hatalar.append(f"{etiket}: yayin_saati okunamadı ({k['yayin_saati']!r}), SS:DD kullan")
        if t and t > date.today():
            hatalar.append(f"{etiket}: yayin_tarihi gelecekte")
        tt = _tarih(k["toplama_tarihi"]) if k["toplama_tarihi"] is not None else None

        if k["ek_var_mi"] == "Evet" and k["ek_dosya_adi"] is None:
            uyarilar.append(f"{etiket}: ek var ama ek_dosya_adi boş")

        metin = str(k["metin"] or "")
        if 0 < len(metin) < 80:
            uyarilar.append(f"{etiket}: metin çok kısa ({len(metin)} karakter), eksik kopyalanmış olabilir")
        for ad, desen in KISISEL_VERI_DESENLERI.items():
            if desen.search(metin) and k["kisisel_veri"] != "Evet":
                uyarilar.append(f"{etiket}: metinde {ad} olabilir ama kisisel_veri 'Evet' değil")

        notlar = str(k["notlar"] or "").lower()
        if re.search(r"\b(olumlu|olumsuz|nötr|notr|pozitif|negatif)\b", notlar):
            uyarilar.append(f"{etiket}: notlarda etiket yorumu var; bağımsız etiketleme için kaldır")

        k["yayin_zamani"] = datetime.combine(t, s).strftime("%Y-%m-%d %H:%M") if t and s else None
        k["yayin_tarihi"] = t.isoformat() if t else k["yayin_tarihi"]
        k["yayin_saati"] = s.strftime("%H:%M") if s else k["yayin_saati"]
        k["toplama_tarihi"] = tt.isoformat() if tt else k["toplama_tarihi"]
        k["seans_disi"] = None if s is None else ("Evet" if (s < time(10, 0) or s >= time(18, 0)) else "Hayır")
        k["metin"] = metin.strip()
        temiz.append(k)

    out = pd.DataFrame(temiz)
    if out.empty:
        return hatalar, uyarilar, out

    tekrar = out[out.duplicated("bildirim_id", keep=False)]["bildirim_id"].unique()
    for b in tekrar:
        hatalar.append(f"bildirim_id {b} birden fazla satırda var")
    ayni_metin = out[out["metin"].ne("") & out.duplicated("metin", keep=False)]
    if len(ayni_metin):
        uyarilar.append(f"Birebir aynı metne sahip {len(ayni_metin)} satır var: {', '.join(ayni_metin['bildirim_id'])}")

    sira = ["bildirim_id", "url", "sirket_kodu", "sirket_adi", "endeks", "yayin_zamani", "yayin_tarihi",
            "yayin_saati", "seans_disi", "bildirim_tipi", "konu", "konu_grubu", "baslik", "metin",
            "ek_var_mi", "ek_dosya_adi", "duzeltme_mi", "kisisel_veri", "toplayan", "toplama_tarihi", "notlar"]
    return hatalar, uyarilar, out[sira]


def ozet(df: pd.DataFrame) -> str:
    if df.empty:
        return "Hiç duyuru yok."
    satirlar = [
        f"Toplam duyuru       : {len(df)} (hedef 50)",
        f"Farklı şirket       : {df['sirket_kodu'].nunique()} (hedef ≥ 8)",
        f"Tek şirketten en çok: {df['sirket_kodu'].value_counts().max()} (hedef ≤ 6)",
        f"Seans dışı          : {(df['seans_disi'] == 'Evet').sum()} (hedef ≥ 5)",
        f"Ek dosyalı          : {(df['ek_var_mi'] == 'Evet').sum()} (hedef ≥ 5)",
        f"Düzeltme bildirimi  : {(df['duzeltme_mi'] == 'Evet').sum()} (hedef ≥ 1)",
        "Endeks dağılımı     : " + ", ".join(f"{k}={v}" for k, v in df["endeks"].value_counts().items()),
        "Konu grubu dağılımı :",
    ]
    satirlar += [f"    {v:>3}  {k}" for k, v in df["konu_grubu"].value_counts().items()]
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("girdi", type=Path)
    p.add_argument("-o", "--cikti", type=Path, default=Path("data/raw/pilot/duyurular_pilot.csv"))
    a = p.parse_args(argv)

    df = oku(a.girdi)
    hatalar, uyarilar, temiz = kontrol_et(df)

    print("=== Özet ===")
    print(ozet(temiz))
    print(f"\n=== Hatalar ({len(hatalar)}) ===")
    print("\n".join(f"  ✗ {h}" for h in hatalar) or "  yok")
    print(f"\n=== Uyarılar ({len(uyarilar)}) ===")
    print("\n".join(f"  ! {u}" for u in uyarilar) or "  yok")

    if hatalar:
        print("\nHatalar düzeltilmeden CSV yazılmadı.")
        return 1
    a.cikti.parent.mkdir(parents=True, exist_ok=True)
    temiz.to_csv(a.cikti, index=False, encoding="utf-8")
    print(f"\nKaydedildi: {a.cikti} ({len(temiz)} satır)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
