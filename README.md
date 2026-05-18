# Depo ve Stok Yönetim Sistemi

Tkinter tabanlı masaüstü depo yönetim uygulaması. JSON kalıcı depolama ve isteğe bağlı SQL Server entegrasyonu destekler.

---

## Dosya Yapısı

```
depo_yonetim/
├── main.py            ← Giriş noktası — buradan çalıştırın
├── depo_sistemi.py    ← İş mantığı: Depo, Urun, Siparis, Kategori, Tedarikci sınıfları
├── veritabani.py      ← SQL Server bağlantısı ve veritabanı işlemleri
├── gui.py             ← Tkinter arayüzü (DepoUygulamasi)
├── depo_verisi.json   ← Otomatik oluşturulan kalıcı veri dosyası
└── README.md          ← Bu dosya
```

---

## Kurulum

### Gereksinimler

- Python 3.10+
- Tkinter (Python ile birlikte gelir)
- SQL Server entegrasyonu kullanılacaksa: `pyodbc`

```bash
pip install pyodbc
```

### SQL Server Kurulumu (İsteğe Bağlı)

`veritabani.py` içindeki `baglan()` fonksiyonunda bağlantı bilgilerini güncelleyin:

```python
conn_str = (
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=localhost;"
    "Database=DepoYonetim;"
    "UID=sa;"
    "PWD=SifreniziGirin;"
    ...
)
```

Ardından tabloları oluşturmak için bir kez çalıştırın:

```python
from veritabani import tablolari_olustur
tablolari_olustur()
```

---

## Çalıştırma

```bash
python main.py
```

---

## Modüller

### `depo_sistemi.py` — İş Mantığı

| Sınıf | Açıklama |
|---|---|
| `Kategori` | Ürün kategorisi (id, ad, açıklama) |
| `Tedarikci` | Tedarikçi bilgileri (id, ad, telefon, aktif) |
| `Urun` | Ürün ve stok yönetimi; `stok_arttir`, `stok_azalt`, `stok_durumu` |
| `Siparis` | Sipariş işlemleri; `siparis_olustur`, `iptal_et`, `durum_guncelle` |
| `Depo` | Merkezi yönetici; `urun_ekle/sil/bul`, `siparis_ver`, `kaydet/yukle` |

### `veritabani.py` — SQL Server Katmanı

Uygulama varsayılan olarak `depo_verisi.json` üzerinden çalışır. SQL Server entegrasyonu etkinleştirildiğinde `veritabani.py` fonksiyonları doğrudan çağrılabilir.

| Fonksiyon | Açıklama |
|---|---|
| `baglan()` | SQL Server bağlantısı döndürür |
| `tablolari_olustur()` | İlk kurulumda tabloları oluşturur |
| `urun_ekle_db / urun_sil_db` | Ürün CRUD işlemleri |
| `stok_guncelle_db` | Stok güncelleme |
| `siparis_ekle_db` | Sipariş kaydeder ve stok düşer |
| `kritik_stok_getir(esik)` | Eşik altındaki ürünleri listeler |
| `toplam_envanter_degeri_db` | Toplam stok değerini hesaplar |

### `gui.py` — Arayüz

`DepoUygulamasi` sınıfı tüm arayüzü yönetir. Doğrudan çalıştırılmaz; `main.py` üzerinden başlatılır.

**Özellikler:**
- Koyu tema, turuncu vurgular
- Ürün listesi, sipariş takibi, raporlama sekmeleri
- Kategoriye özel kritik stok eşiği
- Toast bildirimleri, input validasyonu

---

## Veri Akışı

```
main.py
  └─► gui.py (DepoUygulamasi)
        └─► depo_sistemi.py (Depo, Urun, Siparis...)
              └─► depo_verisi.json  [JSON kalıcı depolama]
              └─► veritabani.py     [SQL Server — isteğe bağlı]
```
