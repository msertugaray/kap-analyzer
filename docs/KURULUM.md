# Geliştirme ortamı kurulumu (Windows)

Her ekip üyesi bu adımları bir kez uygular.

## 1. Ön koşulları kontrol et

PowerShell veya Komut İstemi'ni aç ve şunları çalıştır:

```bash
python --version
git --version
```

- Python **3.11 veya 3.12** görmelisin (`py --list` ile kurulu sürümlere de bakabilirsin). Yoksa python.org'dan 3.12 sürümünü indir. Kurulumda **"Add python.exe to PATH"** kutusunu işaretle.
- Bilgisayarda Anaconda varsa `python` komutu Anaconda'nın Python'unu gösterebilir. Bu sorun değil, sürüm 3.11 veya 3.12 olduğu sürece venv ile çalışır. Anaconda terminali yerine normal PowerShell kullan ve `(base)` yazısı görüyorsan önce `conda deactivate` çalıştır.
- Git yoksa git-scm.com'dan kur. Kurulumdan sonra terminali kapatıp yeniden aç.

Git'i ilk kez kullanıyorsan kimliğini tanıt:

```bash
git config --global user.name "Ad Soyad"
git config --global user.email "github-e-postan@ornek.com"
```

## 2. Depoyu klonla

Projeyi koymak istediğin klasöre geç (örnek: Belgeler):

```bash
cd $HOME\Documents
git clone https://github.com/msertugaray/kap-analyzer.git
cd kap-analyzer
```

## 3. Sanal ortamı oluştur

```bash
py -3.12 -m venv .venv
```

> **Neden `python` değil de `py -3.12`?** Windows'ta `python` komutu çoğu zaman gerçek Python yerine Microsoft Store kısayoluna (`AppData\Local\Microsoft\WindowsApps\python.exe`) gider ve "Python bulunamadı" hatası verir. `py` başlatıcısı yüklü gerçek Python'u bulur. Hangi sürümlerin kurulu olduğunu `py --list` ile görebilirsin. Torch ile uyum için **3.12** kullanıyoruz; yoksa 3.11 de olur.
>
> Kısayolu tamamen kapatmak için: **Ayarlar → Uygulamalar → Gelişmiş uygulama ayarları → Uygulama yürütme diğer adları** → "python.exe" ve "python3.exe" satırlarını **Kapalı** yap.

Bu komut proje klasöründe `.venv` adında bir klasör oluşturur. Bu klasör git'e gönderilmez.

## 4. Sanal ortamı etkinleştir

PowerShell'de:

```bash
.venv\Scripts\Activate.ps1
```

Komut İstemi'nde (cmd):

```bash
.venv\Scripts\activate.bat
```

Satırın başında `(.venv)` görmelisin. Terminal her açıldığında bu adımı tekrarlaman gerekir.

PowerShell "running scripts is disabled" hatası verirse bir kez şunu çalıştır, sonra tekrar etkinleştir:

```bash
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

## 5. Paketleri kur

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Birkaç dakika sürebilir.

## 6. Kurulumu doğrula

```bash
python -c "import pandas, sklearn, statsmodels, streamlit, bs4; print('Kurulum tamam')"
```

`Kurulum tamam` yazısını görmelisin.

## 7. Gizli ayar dosyasını oluştur

```bash
copy .env.example .env
```

Şimdilik içini boş bırakabilirsin. API anahtarları İP3 (BERTurk) ve İP4 (LLM deneyleri) sırasında eklenecek.

## 8. VS Code'u bağla

1. Proje klasörünü VS Code ile aç: `code .`
2. `Ctrl+Shift+P` → **Python: Select Interpreter** → listeden `.venv` içindeki Python'u seç.
3. Yeni bir terminal açtığında `(.venv)` otomatik görünüyorsa bağlantı tamam.

## BERTurk eğitimi için not

`requirements.txt` içindeki `torch`, `transformers` ve `datasets` paketleri birkaç GB yer kaplayabilir. Bilgisayarında GPU yoksa BERTurk eğitimi Google Colab'da yapılacak. Bu durumda yerelde bu üç satırı geçici olarak silip kurulum yapabilirsin, ama dosyadaki değişikliği depoya gönderme.

## Yeni paket eklerken

Bir paket eklersen `requirements.txt` dosyasına da yaz ve pull request ile gönder. Diğerleri `git pull` yaptıktan sonra `pip install -r requirements.txt` komutunu tekrar çalıştırır.
