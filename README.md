# 📈 Otomatik Makroekonomi & Piyasa Takip Panosu

Bu proje; **Python (`pandas`, `numpy`, `yfinance`)** ve **GitHub Actions** kullanılarak oluşturulmuş tam otomatik bir finansal veri analizi ve raporlama sistemidir.

Bot, her iş günü piyasa verilerini otomatik çekerek **1 yıllık kümülatif getiri**, **yıllıklandırılmış oynaklık (risk)** ve **20/50 günlük hareketli ortalama trendlerini** hesaplayıp aşağıdaki yönetici özetini günceller.

### 📊 Güncel Piyasa Özeti
*Son otomatik güncelleme: **2026-12-12 09:13 UTC***

| Varlık              | Sembol   |   Son Fiyat |   1 Yıllık Getiri (%) |   Yıllık Volatilite (%) |   20G Ort. |   50G Ort. | Teknik Görünüm   |
|:--------------------|:---------|------------:|----------------------:|------------------------:|-----------:|-----------:|:-----------------|
| S&P 500 Endeksi     | ^GSPC    |     7066.17 |                  3.5  |                   15.4  |    7267.54 |    7509.68 | Düşüş (Ayı)      |
| Nvidia (NVDA)       | NVDA     |      127.53 |                -26.85 |                   53.53 |     145.56 |     184.58 | Düşüş (Ayı)      |
| Microsoft (MSFT)    | MSFT     |      439.91 |                 -7.31 |                   34.84 |     481.89 |     510.34 | Düşüş (Ayı)      |
| Tesla (TSLA)        | TSLA     |      349.17 |                -23.92 |                   48.58 |     384.07 |     382.03 | Yatay / Karışık  |
| Dolar / TL (USDTRY) | TRY=X    |       51.18 |                 20.12 |                    1.54 |      50.76 |      50.13 | Yükseliş (Boğa)  |

---

### ⚙️ Mimari ve Kullanılan Teknolojiler
- **Veri Çekme & İşleme:** `yfinance`, `pandas`, `numpy`
- **Otomasyon (CI/CD):** GitHub Actions (`cron` zamanlayıcı ile günlük otomatik çalışma ve otomatik commit)
- **Çıktılar:** Otomatik güncellenen `README.md` özet tablosu ve `piyasa_raporu.csv` veri seti
