"""Pilot etiketleme için her etiketleyiciye ayrı Excel dosyası üretir.

Duyurular her etiketleyici için farklı ve sabit bir rastgele sırayla dizilir;
şirket adı gösterilmez (kılavuz K1: yalnızca metne bakılır). Dosyada açılır
listeler, kılavuz özeti ve ilerleme sayacı bulunur.

Kullanım:
    python -m kap_analyzer.araclar.etiket_paketi data/raw/pilot/duyurular_pilot.csv \
        --parti pilot --etiketleyici Helen --etiketleyici Sertug \
        -o data/labels/pilot
"""
from __future__ import annotations

import argparse
import hashlib
import random
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ETIKETLER = ["olumlu", "olumsuz", "notr"]
KURALLAR = [
    "K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8",
    "tablo:yeni-is", "tablo:yatirim", "tablo:sermaye", "tablo:kar-payi",
    "tablo:geri-alim", "tablo:borclanma", "tablo:dava", "tablo:birlesme-satis",
    "tablo:yonetim", "tablo:finansal-sonuc", "tablo:derecelendirme",
    "tablo:rutin", "tablo:diger", "kılavuz eksik",
]
GIRIS_SUTUNLARI = ["etiket", "belirsiz", "dayanak", "not"]

F = "Arial"
BASLIK = Font(name=F, bold=True, color="FFFFFF", size=10)
KOYU = PatternFill("solid", fgColor="1F3864")
GIRIS = PatternFill("solid", fgColor="FFF2CC")
GOVDE = Font(name=F, size=10)
INCE = Side(style="thin", color="BFBFBF")
KUTU = Border(left=INCE, right=INCE, top=INCE, bottom=INCE)

OZET = [
    ("Pilot etiketleme · {parti} · {isim}", Font(name=F, bold=True, size=14, color="1F3864")),
    ("", None),
    ("Soru: Bu açıklamanın içeriği, şirketin faaliyet ve finansal görünümü açısından potansiyel olarak olumlu mu, olumsuz mu, yoksa açık bir yön taşımıyor mu?", Font(name=F, bold=True, size=11)),
    ("", None),
    ("• Yalnızca metne bak (K1). Fiyat grafiğine, haberlere, internete bakma. Ek varsa 'url' bağlantısından KAP'ta aç ve oku.", GOVDE),
    ("• Rutin / idari bildirimler nötr (K2). Yön yoksa nötr (K3). Önemsiz büyüklük nötr: %1 altı önemsiz, %5+ önemli; oran yoksa 'endeks' sütunu kaba ölçek göstergesi (K4).", GOVDE),
    ("• Niyet aşaması → yönlü etiket + belirsiz=1; önemli dava açılması → olumsuz + belirsiz=1 (K5). Karışık haber → net etki; belirlenemiyorsa nötr + belirsiz=1 (K6).", GOVDE),
    ("• Teknik düzeltme nötr, içerik değiştiren düzeltme yönüne göre (K7). Basın haberini yalanlama nötr (K8).", GOVDE),
    ("• Ekip kararları: kâr payı dağıtımı, pay geri alım, bedelsiz artırım, önemli kredi/tahvil, satın alma, varlık satışı, iştirake sermaye, teşvik belgesi → olumlu. Bedelli artırım → finansal sıkıntı gerekçesiyse olumsuz, değilse nötr (stratejik ortağa tahsis istisna: olumlu). Kontrol değişimi → nötr + belirsiz=1.", GOVDE),
    ("• Ayrıntı: docs/ETIKETLEME_KILAVUZU.md (Bölüm 4 karar tablosu, Bölüm 9 ekip kararları).", GOVDE),
    ("", None),
    ("Nasıl doldurulur", Font(name=F, bold=True, size=11)),
    ("• 'Etiketle' sayfasında yalnızca SARI hücreleri doldur: etiket, belirsiz, dayanak (açılır listeler) ve not (kısa gerekçe).", GOVDE),
    ("• dayanak: kararı veren kural (K1–K8) veya karar tablosu satırı (tablo:...). Kılavuz cevap vermiyorsa 'kılavuz eksik'.", GOVDE),
    ("• BAĞIMSIZ çalış: diğer etiketleyiciyle konuşma, dosyasına bakma. Kappa hesaplanana kadar uyuşmazlık tartışılmaz.", Font(name=F, size=10, bold=True, color="C00000")),
    ("• Sıradaki duyuruya geçmeden önce kararını ver; parti bitince dosyayı değiştirme. Tahmini süre 1,5–2 saat; ara vermek serbest.", GOVDE),
    ("• Bitince dosyayı kaydet ve koordinatöre gönder. Dosya KAP metni içerdiği için GitHub'a yüklenmez.", GOVDE),
]


def _sira(df: pd.DataFrame, isim: str, parti: str) -> pd.DataFrame:
    tohum = int(hashlib.sha256(f"{parti}:{isim}".encode()).hexdigest()[:8], 16)
    idx = list(df.index)
    random.Random(tohum).shuffle(idx)
    return df.loc[idx].reset_index(drop=True)


def _satir_yuksekligi(metin: str, genislik: int = 95) -> float:
    satir = sum(max(1, -(-len(p) // genislik)) for p in str(metin).split("\n"))
    return min(409, max(30, 13 * satir))


def paket_olustur(df: pd.DataFrame, isim: str, parti: str, cikti: Path) -> Path:
    df = _sira(df, isim, parti)
    wb = Workbook()

    ws0 = wb.active
    ws0.title = "Nasıl"
    ws0.sheet_view.showGridLines = False
    ws0.column_dimensions["A"].width = 3
    ws0.column_dimensions["B"].width = 120
    for i, (t, f) in enumerate(OZET, start=2):
        c = ws0.cell(row=i, column=2, value=t.format(parti=parti, isim=isim))
        if f:
            c.font = f
        c.alignment = Alignment(wrap_text=True, vertical="top")
    son = len(OZET) + 3
    ws0.cell(row=son, column=2, value="İlerleme").font = Font(name=F, bold=True, size=11)
    ws0.cell(row=son + 1, column=2,
             value=f'=COUNTA(Etiketle!G2:G{len(df) + 1})&" / {len(df)} duyuru etiketlendi"').font = GOVDE

    ws = wb.create_sheet("Etiketle")
    sutunlar = [("sira", 6), ("bildirim_id", 11), ("endeks", 13), ("konu", 26),
                ("metin", 95), ("url", 16), ("etiket", 10), ("belirsiz", 9), ("dayanak", 17), ("not", 34)]
    for j, (ad, gen) in enumerate(sutunlar, start=1):
        c = ws.cell(row=1, column=j, value=ad)
        c.font, c.fill, c.border = BASLIK, KOYU, KUTU
        c.alignment = Alignment(horizontal="center", vertical="center")
        ws.column_dimensions[c.column_letter].width = gen
    ws.freeze_panes = "E2"

    for i, r in df.iterrows():
        satir = i + 2
        ek = " (ekli — url'den aç)" if str(r.get("ek_var_mi", "")) == "Evet" else ""
        degerler = [i + 1, str(r["bildirim_id"]), r["endeks"], f"{r['konu']}{ek}", r["metin"], r["url"],
                    None, None, None, None]
        for j, v in enumerate(degerler, start=1):
            c = ws.cell(row=satir, column=j, value=v)
            c.font, c.border = GOVDE, KUTU
            c.alignment = Alignment(wrap_text=True, vertical="top")
            if j >= 7:
                c.fill = GIRIS
        ws.cell(row=satir, column=6).hyperlink = r["url"]
        ws.cell(row=satir, column=6).value = "KAP'ta aç"
        ws.cell(row=satir, column=6).font = Font(name=F, size=10, color="0563C1", underline="single")
        ws.cell(row=satir, column=2).number_format = "@"
        ws.row_dimensions[satir].height = _satir_yuksekligi(r["metin"])

    wl = wb.create_sheet("Listeler")
    for k, (baslik, liste) in enumerate((("etiket", ETIKETLER), ("belirsiz", ["0", "1"]), ("dayanak", KURALLAR)), start=1):
        wl.cell(row=1, column=k, value=baslik)
        for m, v in enumerate(liste, start=2):
            wl.cell(row=m, column=k, value=v)
    wl.sheet_state = "hidden"

    n = len(df) + 1
    for kol, lst_kol, uzun in (("G", "A", len(ETIKETLER)), ("H", "B", 2), ("I", "C", len(KURALLAR))):
        dv = DataValidation(type="list", formula1=f"=Listeler!${lst_kol}$2:${lst_kol}${uzun + 1}",
                            allow_blank=True, showErrorMessage=True,
                            errorTitle="Listeden seç", error="Lütfen açılır listeden bir değer seç.")
        dv.add(f"{kol}2:{kol}{n}")
        ws.add_data_validation(dv)

    wb.active = 1
    cikti.mkdir(parents=True, exist_ok=True)
    yol = cikti / f"etiket_{isim.lower()}.xlsx"
    wb.save(yol)
    return yol


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("duyurular", type=Path, help="veri_kontrol çıktısı CSV")
    p.add_argument("--parti", required=True)
    p.add_argument("--etiketleyici", action="append", required=True)
    p.add_argument("-o", "--cikti", type=Path, required=True)
    a = p.parse_args(argv)
    df = pd.read_csv(a.duyurular, dtype=str, keep_default_na=False)
    for isim in a.etiketleyici:
        print("Oluşturuldu:", paket_olustur(df, isim, a.parti, a.cikti))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
