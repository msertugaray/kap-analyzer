"""Pilot veri toplama Excel şablonunu üretir.

Kullanım:
    python -m kap_analyzer.araclar.sablon_olustur data/sablonlar/KAP_pilot_veri_toplama.xlsx
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter
import sys

OUT = sys.argv[1]
F = "Arial"
wb = Workbook()

hdr_font = Font(name=F, bold=True, color="FFFFFF", size=10)
hdr_fill = PatternFill("solid", fgColor="1F3864")
opt_fill = PatternFill("solid", fgColor="44546A")
inp_fill = PatternFill("solid", fgColor="FFF2CC")
ex_font = Font(name=F, italic=True, color="7F7F7F", size=10)
body = Font(name=F, size=10)
thin = Side(style="thin", color="BFBFBF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap_top = Alignment(wrap_text=True, vertical="top")

# (başlık, genişlik, zorunlu, açıklama)
COLS = [
 ("bildirim_id", 13, True, "KAP bildirim numarası. Adres çubuğundaki son sayı: kap.org.tr/tr/Bildirim/1234567 → 1234567"),
 ("url", 34, True, "Bildirimin tam adresi."),
 ("sirket_kodu", 11, True, "Borsa kodu, büyük harf. Örn. THYAO"),
 ("sirket_adi", 26, True, "Şirketin KAP'taki adı."),
 ("endeks", 16, True, "Şirketin dahil olduğu en dar endeks. Ölçek çeşitliliği için gerekli."),
 ("yayin_tarihi", 12, True, "Bildirimin yayın tarihi (GG.AA.YYYY)."),
 ("yayin_saati", 10, True, "Yayın saati (SS:DD). Seans dışı bildirimleri ayırmak için gerekli."),
 ("bildirim_tipi", 22, True, "KAP'taki bildirim tipi. Pilotta çoğunlukla Özel Durum Açıklaması."),
 ("konu", 28, True, "KAP'ın bildirim sayfasında yazan 'Konu' alanı, aynen."),
 ("konu_grubu", 30, True, "Bizim gruplamamız; dağılımı kontrol etmek için. Listeden seç."),
 ("baslik", 30, False, "Bildirim başlığı / özet satırı (varsa)."),
 ("metin", 60, True, "Açıklamanın tam metni. Sayfadan kopyala-yapıştır; tablo varsa satırlar halinde kalabilir."),
 ("ek_var_mi", 10, True, "Bildirimde PDF/ek dosya var mı?"),
 ("ek_dosya_adi", 22, False, "Ek varsa indirip data/raw/pilot/ekler/ klasörüne kaydet; dosya adını buraya yaz. Ek metnini kopyalamana gerek yok."),
 ("duzeltme_mi", 11, True, "Önceki bir bildirimi düzelten/güncelleyen bildirim mi? (Başlıkta 'Düzeltme', 'Güncelleme' vb.)"),
 ("kisisel_veri", 11, True, "Metinde kişi adı dışında kişisel veri (T.C. no, adres, telefon vb.) var mı? Varsa yine de kopyala, temizleme kodunda ayıklanacak."),
 ("toplayan", 12, True, "Toplayan kişi."),
 ("toplama_tarihi", 13, True, "Bu satırı doldurduğun tarih."),
 ("notlar", 30, False, "Teknik not (sayfa yüklenmedi, metin kesik vb.). Olumlu/olumsuz yorumu YAZMA: pilot etiketlemeyi etkiler."),
]

ENDEKS = ["BIST 30", "BIST 100 (BIST 30 dışı)", "BIST 100 dışı"]
TIP = ["Özel Durum Açıklaması", "Diğer"]
KONU_GRUBU = [
 "Yeni iş ilişkisi / sözleşme / ihale",
 "Yatırım / kapasite / tesis",
 "Sermaye artırımı / azaltımı",
 "Kâr payı",
 "Pay geri alım",
 "Borçlanma aracı ihracı",
 "Dava / hukuki süreç / ceza",
 "Birleşme / devralma / satış",
 "Yönetim / personel değişikliği",
 "Finansal sonuç / beklenti",
 "Kredi derecelendirme",
 "Rutin / idari bildirim",
 "Diğer",
]
EH = ["Evet", "Hayır"]
TOPLAYAN = ["Alper", "Helen", "Sertuğ"]

# ---------------- Sayfa: Nasıl doldurulur ----------------
ws0 = wb.active
ws0.title = "Nasıl doldurulur"
ws0.sheet_view.showGridLines = False
ws0.column_dimensions["A"].width = 3
ws0.column_dimensions["B"].width = 110
lines = [
 ("KAP Analyzer · Pilot veri toplama şablonu (50 duyuru)", Font(name=F, bold=True, size=14, color="1F3864")),
 ("", None),
 ("Nereye yazılır", Font(name=F, bold=True, size=11)),
 ("• Yalnızca 'Duyurular' sayfasındaki SARI hücreleri doldur. Her satır bir duyuru. 3. satırdan başla.", body),
 ("• 2. satır gri italik ÖRNEK satırdır; biçimi göstermek için var, olduğu gibi bırak (kontrol scripti onu atlar).", body),
 ("• Koyu lacivert başlıklar zorunlu, gri başlıklar isteğe bağlı alanlardır. Başlığın üzerine gelince açıklaması görünür.", body),
 ("• Açılır listesi olan sütunlarda (endeks, bildirim_tipi, konu_grubu, Evet/Hayır, toplayan) listeden seç, elle yazma.", body),
 ("• 'Dağılım' sayfası sen doldurdukça kendini günceller: hangi konu grubundan kaç duyuru olduğunu ve hedefi gösterir.", body),
 ("", None),
 ("Hangi duyurular seçilmeli", Font(name=F, bold=True, size=11)),
 ("• En az 8–10 farklı şirket; tek şirketten en fazla 6 duyuru.", body),
 ("• Ölçek karışık olsun: BIST 30'dan, BIST 100'ün geri kalanından ve BIST 100 dışından şirketler. Aynı tutarlı bir sözleşme küçük şirket için büyük, büyük şirket için küçük etki taşır; kılavuzun bunu çözebilmesi için örnek lazım.", body),
 ("• Konular dağılsın: 'Dağılım' sayfasındaki hedefleri yakalamaya çalış. Rutin bildirimlerden de birkaç tane olsun (nötr sınıf için).", body),
 ("• Zorluk karışık olsun: açıkça iyi haber, açıkça kötü haber, nötr ve 'bunu nasıl etiketleriz?' dedirtenler. Sadece çarpıcı haberleri seçme; kappa yapay olarak yüksek çıkar.", body),
 ("• Birkaç seans dışı (10:00 öncesi / 18:00 sonrası) bildirim, birkaç PDF ekli bildirim ve 1–2 düzeltme bildirimi olsun.", body),
 ("• Son 1–2 yıla yay; hepsi aynı haftadan olmasın.", body),
 ("", None),
 ("Dikkat", Font(name=F, bold=True, size=11, color="C00000")),
 ("• Olumlu / olumsuz / nötr ETİKET VERME, notlara yorum da yazma. Etiketleme ayrı ve bağımsız yapılacak.", body),
 ("• Bu dosya KAP metni içerdiği için GitHub'a YÜKLENMEZ (depo herkese açık). Bitince ekiple özel kanaldan paylaş; depoda data/raw/pilot/ klasörüne konur.", body),
 ("• Ek dosyaları indirirsen data/raw/pilot/ekler/ klasörüne bildirim_id adıyla kaydet (örn. 1234567.pdf).", body),
 ("• Metni kopyalarken sayfa menülerini, 'Yukarıdaki açıklamalarımız...' gibi standart dipnotları almana gerek yok; asıl açıklama metni yeter.", body),
 ("", None),
 ("Bitince", Font(name=F, bold=True, size=11)),
 ("• Dosyayı kaydet ve Sertuğ'a gönder. Kontrol scripti boş alanları, tarih biçimini, tekrar eden bildirimleri ve dağılımı kontrol edip CSV'ye çevirecek.", body),
]
for i, (t, f) in enumerate(lines, start=2):
    c = ws0.cell(row=i, column=2, value=t)
    if f: c.font = f
    c.alignment = Alignment(wrap_text=True, vertical="top")

# ---------------- Sayfa: Duyurular ----------------
ws = wb.create_sheet("Duyurular")
ws.freeze_panes = "C3"
for j, (name, w, req, desc) in enumerate(COLS, start=1):
    c = ws.cell(row=1, column=j, value=name)
    c.font = hdr_font
    c.fill = hdr_fill if req else opt_fill
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = box
    c.comment = Comment(("Zorunlu. " if req else "İsteğe bağlı. ") + desc, "KAP Analyzer", width=320, height=120)
    ws.column_dimensions[get_column_letter(j)].width = w
ws.row_dimensions[1].height = 22

from datetime import date, time
example = {
 "bildirim_id": "ÖRNEK",
 "url": "https://www.kap.org.tr/tr/Bildirim/0000000",
 "sirket_kodu": "ABCDE",
 "sirket_adi": "Örnek Sanayi A.Ş. (kurgusal)",
 "endeks": "BIST 100 dışı",
 "yayin_tarihi": date(2026, 3, 12),
 "yayin_saati": time(18, 42),
 "bildirim_tipi": "Özel Durum Açıklaması",
 "konu": "Yeni İş İlişkisi",
 "konu_grubu": "Yeni iş ilişkisi / sözleşme / ihale",
 "baslik": "Yurt dışı müşteri ile tedarik sözleşmesi",
 "metin": "Şirketimiz ile yurt dışında yerleşik bir müşteri arasında ... tutarında tedarik sözleşmesi imzalanmıştır. (Biçim örneğidir; gerçek bir bildirim değildir.)",
 "ek_var_mi": "Hayır",
 "ek_dosya_adi": None,
 "duzeltme_mi": "Hayır",
 "kisisel_veri": "Hayır",
 "toplayan": "Alper",
 "toplama_tarihi": date(2026, 11, 29),
 "notlar": "Bu satır biçim örneğidir, silme.",
}
for j, (name, *_ ) in enumerate(COLS, start=1):
    c = ws.cell(row=2, column=j, value=example[name])
    c.font = ex_font
    c.alignment = wrap_top
    c.border = box

FIRST, LAST = 3, 102   # 100 satırlık giriş alanı (hedef 50)
idx = {n: i for i, (n, *_) in enumerate(COLS, start=1)}
for r in range(FIRST, LAST + 1):
    for j, (name, *_ ) in enumerate(COLS, start=1):
        c = ws.cell(row=r, column=j)
        c.fill = inp_fill
        c.font = body
        c.border = box
        c.alignment = wrap_top
for r in range(2, LAST + 1):
    ws.cell(row=r, column=idx["yayin_tarihi"]).number_format = "DD.MM.YYYY"
    ws.cell(row=r, column=idx["toplama_tarihi"]).number_format = "DD.MM.YYYY"
    ws.cell(row=r, column=idx["yayin_saati"]).number_format = "HH:MM"
    ws.cell(row=r, column=idx["bildirim_id"]).number_format = "@"
    ws.cell(row=r, column=idx["sirket_kodu"]).number_format = "@"

# Listeler gizli sayfada
wl = wb.create_sheet("Listeler")
for col, (title, vals) in enumerate([("endeks", ENDEKS), ("bildirim_tipi", TIP), ("konu_grubu", KONU_GRUBU), ("evet_hayir", EH), ("toplayan", TOPLAYAN)], start=1):
    wl.cell(row=1, column=col, value=title).font = Font(name=F, bold=True)
    for i, v in enumerate(vals, start=2):
        wl.cell(row=i, column=col, value=v).font = body
wl.sheet_state = "hidden"

def lst(colname, listcol, n):
    L = get_column_letter(listcol)
    dv = DataValidation(type="list", formula1=f"=Listeler!${L}$2:${L}${n+1}", allow_blank=True,
                        showErrorMessage=True, errorTitle="Listeden seç", error="Lütfen açılır listeden bir değer seç.")
    C = get_column_letter(idx[colname])
    dv.add(f"{C}{FIRST}:{C}{LAST}")
    ws.add_data_validation(dv)

lst("endeks", 1, len(ENDEKS))
lst("bildirim_tipi", 2, len(TIP))
lst("konu_grubu", 3, len(KONU_GRUBU))
for n in ("ek_var_mi", "duzeltme_mi", "kisisel_veri"):
    lst(n, 4, 2)
lst("toplayan", 5, len(TOPLAYAN))

C = get_column_letter(idx["yayin_tarihi"])
dv = DataValidation(type="date", operator="between", formula1="DATE(2015,1,1)", formula2="DATE(2030,12,31)",
                    showErrorMessage=True, errorTitle="Tarih", error="GG.AA.YYYY biçiminde bir tarih gir.")
dv.add(f"{C}{FIRST}:{C}{LAST}"); ws.add_data_validation(dv)
C = get_column_letter(idx["yayin_saati"])
dv = DataValidation(type="time", operator="between", formula1="0", formula2="0.999988",
                    showErrorMessage=True, errorTitle="Saat", error="SS:DD biçiminde bir saat gir (örn. 18:42).")
dv.add(f"{C}{FIRST}:{C}{LAST}"); ws.add_data_validation(dv)
C = get_column_letter(idx["bildirim_id"])
dv = DataValidation(type="custom", formula1=f"COUNTIF(${C}${FIRST}:${C}${LAST},{C}{FIRST})=1",
                    showErrorMessage=True, errorTitle="Tekrar", error="Bu bildirim_id zaten girilmiş.")
dv.add(f"{C}{FIRST}:{C}{LAST}"); ws.add_data_validation(dv)

# ---------------- Sayfa: Dağılım ----------------
wd = wb.create_sheet("Dağılım")
wd.sheet_view.showGridLines = False
for col, w in zip("ABCDE", (38, 12, 12, 14, 3)):
    wd.column_dimensions[col].width = w
wd["A1"] = "Dağılım kontrolü (otomatik)"; wd["A1"].font = Font(name=F, bold=True, size=13, color="1F3864")
wd["A2"] = "Duyurular sayfası doldukça güncellenir. Hedefler öneridir; durum 'Eksik' ise o gruptan biraz daha ekle."
wd["A2"].font = Font(name=F, italic=True, size=9, color="595959")

def rng(name):
    L = get_column_letter(idx[name]); return f"Duyurular!${L}${FIRST}:${L}${LAST}"

def head(r, labels):
    for j, t in enumerate(labels, start=1):
        c = wd.cell(row=r, column=j, value=t)
        c.font = hdr_font; c.fill = hdr_fill; c.border = box
        c.alignment = Alignment(horizontal="center" if j > 1 else "left")

def row(r, label, formula, target=None, mode="min"):
    a = wd.cell(row=r, column=1, value=label); a.font = body; a.border = box
    b = wd.cell(row=r, column=2, value=formula); b.font = body; b.border = box; b.alignment = Alignment(horizontal="center")
    c = wd.cell(row=r, column=3, value=target); c.font = Font(name=F, size=10, color="0000FF"); c.border = box; c.alignment = Alignment(horizontal="center")
    if target is not None:
        cond = f"B{r}>=C{r}" if mode == "min" else f"B{r}<=C{r}"
        d = wd.cell(row=r, column=4, value=f'=IF({cond},"Tamam","Eksik")' if mode=="min" else f'=IF({cond},"Tamam","Fazla")')
    else:
        d = wd.cell(row=r, column=4)
    d.font = body; d.border = box; d.alignment = Alignment(horizontal="center")

r = 4
head(r, ["Genel", "Sayı", "Hedef", "Durum"]); r += 1
ID = rng("bildirim_id"); SK = rng("sirket_kodu")
row(r, "Toplam duyuru", f"=COUNTA({ID})", 50); r += 1
row(r, "Farklı şirket sayısı", f'=SUMPRODUCT(({SK}<>"")/COUNTIF({SK},{SK}&""))', 8); r += 1
row(r, "Tek şirketten en fazla duyuru", f"=SUMPRODUCT(MAX(({SK}<>\"\")*COUNTIF({SK},{SK}&\"\")))", 6, "max"); r += 1
row(r, "Seans dışı (10:00 öncesi / 18:00 sonrası)", f'=SUMPRODUCT(({rng("yayin_saati")}<>"")*(({rng("yayin_saati")}<TIME(10,0,0))+({rng("yayin_saati")}>=TIME(18,0,0))>0))', 5); r += 1
row(r, "PDF / ek dosyalı", f'=COUNTIF({rng("ek_var_mi")},"Evet")', 5); r += 1
row(r, "Düzeltme bildirimi", f'=COUNTIF({rng("duzeltme_mi")},"Evet")', 1); r += 1
row(r, "Kişisel veri içeren", f'=COUNTIF({rng("kisisel_veri")},"Evet")'); r += 1
row(r, "Boş zorunlu hücre içeren satır", None); 
req_cols = [n for n, w, q, d in COLS if q]
parts = "+".join(f'(Duyurular!{get_column_letter(idx[n])}{FIRST}:{get_column_letter(idx[n])}{LAST}="")' for n in req_cols)
wd.cell(row=r, column=2, value=f'=SUMPRODUCT((Duyurular!A{FIRST}:A{LAST}<>"")*(({parts})>0))')
wd.cell(row=r, column=3, value=0)
wd.cell(row=r, column=4, value=f'=IF(B{r}<=C{r},"Tamam","Eksik alan var")')
r += 2

head(r, ["Ölçek (endeks)", "Sayı", "Hedef", "Durum"]); r += 1
for e, t in zip(ENDEKS, (12, 10, 10)):
    row(r, e, f'=COUNTIF({rng("endeks")},"{e}")', t); r += 1
r += 1

head(r, ["Konu grubu", "Sayı", "Hedef", "Durum"]); r += 1
KH = {"Yeni iş ilişkisi / sözleşme / ihale": 6, "Yatırım / kapasite / tesis": 4, "Sermaye artırımı / azaltımı": 4,
      "Kâr payı": 3, "Pay geri alım": 3, "Borçlanma aracı ihracı": 3, "Dava / hukuki süreç / ceza": 4,
      "Birleşme / devralma / satış": 3, "Yönetim / personel değişikliği": 3, "Finansal sonuç / beklenti": 4,
      "Kredi derecelendirme": 2, "Rutin / idari bildirim": 5, "Diğer": 0}
for k in KONU_GRUBU:
    row(r, k, f'=COUNTIF({rng("konu_grubu")},"{k}")', KH[k]); r += 1
r += 1
wd.cell(row=r, column=1, value="Hedef sütunundaki mavi sayılar öneridir; danışmanla değiştirilebilir. Konu hedeflerinin toplamı 44; kalanı serbest.").font = Font(name=F, italic=True, size=9, color="595959")

wb.move_sheet("Dağılım", offset=-1)  # Nasıl doldurulur, Duyurular, Dağılım, Listeler
wb.active = 1
wb.save(OUT)
print("saved", OUT)
