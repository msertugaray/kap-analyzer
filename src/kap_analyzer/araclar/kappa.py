"""İki etiketleyici arasındaki uyumu ölçer, hakem dosyasını ve referans etiketleri üretir.

Alt komutlar:

  uyum      İki etiket dosyasını karşılaştırır: Cohen kappa (+ %95 bootstrap güven
            aralığı), gözlenen uyum, sınıf bazlı uyum, karışıklık matrisi ve
            (duyuru dosyası verilirse) konu grubuna göre uyum. Uyuşmazlıklar için
            hakemin dolduracağı Excel dosyasını yazar.

  referans  İki etiket dosyası ve doldurulmuş hakem dosyasından nihai referans
            etiketleri üretir (uzlaşı veya hakem kararı).

Kullanım:
    python -m kap_analyzer.araclar.kappa uyum A.xlsx B.xlsx \
        --duyurular data/raw/pilot/duyurular_pilot.csv --hakem-dosyasi data/labels/pilot/hakem.xlsx
    python -m kap_analyzer.araclar.kappa referans A.xlsx B.xlsx data/labels/pilot/hakem.xlsx \
        -o data/labels/pilot/referans.csv
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score, confusion_matrix

ETIKETLER = ["olumlu", "olumsuz", "notr"]
HEDEF_KAPPA = 0.70


# ---------------------------------------------------------------- okuma
def etiket_oku(yol: Path) -> pd.DataFrame:
    """Etiket dosyasını (etiket paketi xlsx'i veya CSV) okur ve doğrular."""
    if yol.suffix.lower() in {".xlsx", ".xlsm"}:
        df = pd.read_excel(yol, sheet_name="Etiketle", dtype=str)
    else:
        df = pd.read_csv(yol, dtype=str, keep_default_na=False)
    df.columns = [c.strip() for c in df.columns]
    for c in ("bildirim_id", "etiket"):
        if c not in df.columns:
            sys.exit(f"HATA: {yol.name} dosyasında '{c}' sütunu yok")
    for c in ("belirsiz", "dayanak", "not"):
        if c not in df.columns:
            df[c] = ""
    df = df[["bildirim_id", "etiket", "belirsiz", "dayanak", "not"]].fillna("")
    df["bildirim_id"] = df["bildirim_id"].astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    df["etiket"] = df["etiket"].str.strip().str.lower().replace({"nötr": "notr"})
    df["belirsiz"] = df["belirsiz"].astype(str).str.strip().replace({"": "0", "0.0": "0", "1.0": "1"})
    df = df[df["bildirim_id"] != ""]
    return df.reset_index(drop=True)


def dogrula(df: pd.DataFrame, ad: str) -> list[str]:
    hatalar = []
    bos = df[df["etiket"] == ""]["bildirim_id"].tolist()
    if bos:
        hatalar.append(f"{ad}: {len(bos)} duyuru etiketlenmemiş ({', '.join(bos[:10])}{' …' if len(bos) > 10 else ''})")
    gecersiz = df[(df["etiket"] != "") & ~df["etiket"].isin(ETIKETLER)]
    for _, r in gecersiz.iterrows():
        hatalar.append(f"{ad}: {r['bildirim_id']} geçersiz etiket {r['etiket']!r}")
    tekrar = df[df.duplicated("bildirim_id", keep=False)]["bildirim_id"].unique()
    for b in tekrar:
        hatalar.append(f"{ad}: {b} birden fazla kez etiketlenmiş")
    return hatalar


def birlestir(a: pd.DataFrame, b: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    hatalar = dogrula(a, "A") + dogrula(b, "B")
    sa, sb = set(a["bildirim_id"]), set(b["bildirim_id"])
    if sa != sb:
        hatalar.append(f"Dosyalar farklı duyurular içeriyor: yalnız A'da {sorted(sa - sb)[:10]}, yalnız B'de {sorted(sb - sa)[:10]}")
    m = a.merge(b, on="bildirim_id", suffixes=("_a", "_b"))
    return m, hatalar


# ---------------------------------------------------------------- metrikler
def bootstrap_kappa(ya, yb, n: int = 2000, tohum: int = 42) -> tuple[float, float]:
    rng = np.random.default_rng(tohum)
    ya, yb = np.asarray(ya), np.asarray(yb)
    degerler = []
    for _ in range(n):
        i = rng.integers(0, len(ya), len(ya))
        if len(set(ya[i]) | set(yb[i])) < 2:
            continue
        degerler.append(cohen_kappa_score(ya[i], yb[i], labels=ETIKETLER))
    return float(np.percentile(degerler, 2.5)), float(np.percentile(degerler, 97.5))


def uyum_raporu(m: pd.DataFrame, duyurular: pd.DataFrame | None = None) -> dict:
    ya, yb = m["etiket_a"].tolist(), m["etiket_b"].tolist()
    k = cohen_kappa_score(ya, yb, labels=ETIKETLER)
    alt, ust = bootstrap_kappa(ya, yb)
    cm = pd.DataFrame(confusion_matrix(ya, yb, labels=ETIKETLER),
                      index=[f"A:{e}" for e in ETIKETLER], columns=[f"B:{e}" for e in ETIKETLER])
    sinif = []
    for e in ETIKETLER:
        ia, ib = m["etiket_a"] == e, m["etiket_b"] == e
        birlesim = (ia | ib).sum()
        sinif.append({"sinif": e, "A_sayisi": int(ia.sum()), "B_sayisi": int(ib.sum()),
                      "ikisi_de": int((ia & ib).sum()),
                      "uyum_orani": round((ia & ib).sum() / birlesim, 3) if birlesim else None})
    rapor = {
        "n": len(m),
        "gozlenen_uyum": round(float((m["etiket_a"] == m["etiket_b"]).mean()), 3),
        "kappa": round(float(k), 3),
        "kappa_ga95": (round(alt, 3), round(ust, 3)),
        "hedef": HEDEF_KAPPA,
        "hedefe_ulasti": bool(k >= HEDEF_KAPPA),
        "karisiklik": cm,
        "sinif": pd.DataFrame(sinif),
        "belirsiz_A": int((m["belirsiz_a"] == "1").sum()),
        "belirsiz_B": int((m["belirsiz_b"] == "1").sum()),
        "uyusmazlik": m[m["etiket_a"] != m["etiket_b"]].copy(),
    }
    if duyurular is not None and "konu_grubu" in duyurular.columns:
        d = m.merge(duyurular[["bildirim_id", "konu_grubu"]], on="bildirim_id", how="left")
        rapor["konu"] = (d.assign(uyum=d["etiket_a"] == d["etiket_b"])
                         .groupby("konu_grubu")["uyum"].agg(n="size", uyum_orani="mean")
                         .round(3).sort_values("uyum_orani"))
    return rapor


def raporu_yaz(r: dict) -> str:
    s = [
        "=== Etiketleyiciler arası uyum ===",
        f"Duyuru sayısı      : {r['n']}",
        f"Gözlenen uyum      : %{r['gozlenen_uyum'] * 100:.1f}",
        f"Cohen kappa        : {r['kappa']:.3f}  (%95 GA: {r['kappa_ga95'][0]:.3f} – {r['kappa_ga95'][1]:.3f})",
        f"Hedef (≥ {r['hedef']:.2f})     : {'ULAŞILDI' if r['hedefe_ulasti'] else 'ULAŞILAMADI → kılavuz revizyonu gerekli'}",
        f"Belirsiz işaretli  : A={r['belirsiz_A']}, B={r['belirsiz_B']}",
        "",
        "Karışıklık matrisi (satır A, sütun B):",
        r["karisiklik"].to_string(),
        "",
        "Sınıf bazlı uyum:",
        r["sinif"].to_string(index=False),
    ]
    if "konu" in r:
        s += ["", "Konu grubuna göre uyum (en düşükten):", r["konu"].to_string()]
    s += ["", f"Uyuşmazlık: {len(r['uyusmazlik'])} duyuru → hakeme gidecek"]
    return "\n".join(s)


# ---------------------------------------------------------------- hakem dosyası
def hakem_dosyasi_yaz(uyusmazlik: pd.DataFrame, duyurular: pd.DataFrame | None, yol: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    d = uyusmazlik
    if duyurular is not None:
        d = d.merge(duyurular[["bildirim_id", "endeks", "konu", "metin", "url"]], on="bildirim_id", how="left")
    wb = Workbook()
    ws = wb.active
    ws.title = "Hakem"
    kol = ["bildirim_id", "endeks", "konu", "metin", "url",
           "etiket_a", "belirsiz_a", "dayanak_a", "not_a",
           "etiket_b", "belirsiz_b", "dayanak_b", "not_b", "nihai_etiket", "gerekce"]
    gen = [11, 13, 24, 80, 12, 10, 8, 14, 26, 10, 8, 14, 26, 12, 40]
    for j, (c, g) in enumerate(zip(kol, gen), start=1):
        h = ws.cell(row=1, column=j, value=c)
        h.font = Font(name="Arial", bold=True, color="FFFFFF")
        h.fill = PatternFill("solid", fgColor="1F3864")
        ws.column_dimensions[h.column_letter].width = g
    for i, (_, r) in enumerate(d.iterrows(), start=2):
        for j, c in enumerate(kol, start=1):
            v = r.get(c, "") if c not in ("nihai_etiket", "gerekce") else None
            x = ws.cell(row=i, column=j, value=v)
            x.font = Font(name="Arial", size=10)
            x.alignment = Alignment(wrap_text=True, vertical="top")
            if c in ("nihai_etiket", "gerekce"):
                x.fill = PatternFill("solid", fgColor="FFF2CC")
        if "url" in d.columns and r.get("url"):
            ws.cell(row=i, column=5).hyperlink = r["url"]
            ws.cell(row=i, column=5).value = "KAP'ta aç"
    dv = DataValidation(type="list", formula1='"olumlu,olumsuz,notr"', allow_blank=True)
    dv.add(f"N2:N{max(2, len(d) + 1)}")
    ws.add_data_validation(dv)
    ws.freeze_panes = "B2"
    yol.parent.mkdir(parents=True, exist_ok=True)
    wb.save(yol)


# ---------------------------------------------------------------- referans
def referans_uret(m: pd.DataFrame, hakem: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    hakem = hakem.copy()
    hakem["bildirim_id"] = hakem["bildirim_id"].astype(str).str.replace(r"\.0$", "", regex=True)
    hakem["nihai_etiket"] = hakem["nihai_etiket"].fillna("").astype(str).str.strip().str.lower()
    hatalar = []
    uyusmayan = set(m.loc[m["etiket_a"] != m["etiket_b"], "bildirim_id"])
    hk = hakem.set_index("bildirim_id")
    for b in sorted(uyusmayan):
        if b not in hk.index or hk.loc[b, "nihai_etiket"] not in ETIKETLER:
            hatalar.append(f"{b}: hakem kararı eksik veya geçersiz")
    satirlar = []
    for _, r in m.iterrows():
        if r["etiket_a"] == r["etiket_b"]:
            satirlar.append({"bildirim_id": r["bildirim_id"], "nihai_etiket": r["etiket_a"], "kaynak": "uzlasi",
                             "belirsiz": int("1" in (r["belirsiz_a"], r["belirsiz_b"]))})
        elif r["bildirim_id"] in hk.index:
            satirlar.append({"bildirim_id": r["bildirim_id"], "nihai_etiket": hk.loc[r["bildirim_id"], "nihai_etiket"],
                             "kaynak": "hakem", "belirsiz": int("1" in (r["belirsiz_a"], r["belirsiz_b"]))})
    return pd.DataFrame(satirlar), hatalar


# ---------------------------------------------------------------- CLI
def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = p.add_subparsers(dest="komut", required=True)
    u = alt.add_parser("uyum")
    u.add_argument("a", type=Path)
    u.add_argument("b", type=Path)
    u.add_argument("--duyurular", type=Path)
    u.add_argument("--hakem-dosyasi", type=Path)
    rf = alt.add_parser("referans")
    rf.add_argument("a", type=Path)
    rf.add_argument("b", type=Path)
    rf.add_argument("hakem", type=Path)
    rf.add_argument("-o", "--cikti", type=Path, required=True)
    arg = p.parse_args(argv)

    m, hatalar = birlestir(etiket_oku(arg.a), etiket_oku(arg.b))
    if hatalar:
        print("Dosyalarda sorun var, uyum hesaplanmadı:\n" + "\n".join(f"  ✗ {h}" for h in hatalar))
        return 1

    if arg.komut == "uyum":
        duy = pd.read_csv(arg.duyurular, dtype=str, keep_default_na=False) if arg.duyurular else None
        r = uyum_raporu(m, duy)
        print(raporu_yaz(r))
        if arg.hakem_dosyasi:
            hakem_dosyasi_yaz(r["uyusmazlik"], duy, arg.hakem_dosyasi)
            print(f"\nHakem dosyası: {arg.hakem_dosyasi}")
        return 0

    hakem = pd.read_excel(arg.hakem, sheet_name="Hakem", dtype=str) if arg.hakem.suffix == ".xlsx" \
        else pd.read_csv(arg.hakem, dtype=str, keep_default_na=False)
    ref, hatalar = referans_uret(m, hakem)
    if hatalar:
        print("Hakem dosyası eksik:\n" + "\n".join(f"  ✗ {h}" for h in hatalar))
        return 1
    arg.cikti.parent.mkdir(parents=True, exist_ok=True)
    ref.to_csv(arg.cikti, index=False, encoding="utf-8")
    print(ref["nihai_etiket"].value_counts().to_string())
    print(f"\nReferans etiketler: {arg.cikti} ({len(ref)} duyuru; {(ref['kaynak'] == 'hakem').sum()} hakem kararı)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
