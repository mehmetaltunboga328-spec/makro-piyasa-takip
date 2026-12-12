from datetime import datetime
import numpy as np
import pandas as pd
import yfinance as yf

VARLIKLAR = {
    "S&P 500 Endeksi": "^GSPC",
    "Nvidia (NVDA)": "NVDA",
    "Microsoft (MSFT)": "MSFT",
    "Tesla (TSLA)": "TSLA",
    "Dolar / TL (USDTRY)": "TRY=X",
}


def piyasa_analizi_yap():
    sonuclar = []

    for ad, sembol in VARLIKLAR.items():
        veri = yf.download(sembol, period="1y", interval="1d", progress=False)
        if veri.empty:
            continue

        # MultiIndex kolon gelirse düzleştir
        if isinstance(veri.columns, pd.MultiIndex):
            veri.columns = veri.columns.get_level_values(0)

        kapanis = veri["Close"].dropna()
        son_fiyat = float(kapanis.iloc[-1])
        ilk_fiyat = float(kapanis.iloc[0])

        yillik_getiri = ((son_fiyat - ilk_fiyat) / ilk_fiyat) * 100
        gunluk_getiri = kapanis.pct_change().dropna()
        yillik_volatilite = float(gunluk_getiri.std() * np.sqrt(252) * 100)

        sma_20 = float(kapanis.rolling(20).mean().iloc[-1])
        sma_50 = float(kapanis.rolling(50).mean().iloc[-1])
        trend = (
            "Yükseliş (Boğa)"
            if son_fiyat > sma_20 > sma_50
            else ("Düşüş (Ayı)" if son_fiyat < sma_20 < sma_50 else "Yatay / Karışık")
        )

        sonuclar.append({
            "Varlık": ad,
            "Sembol": sembol,
            "Son Fiyat": round(son_fiyat, 2),
            "1 Yıllık Getiri (%)": round(yillik_getiri, 2),
            "Yıllık Volatilite (%)": round(yillik_volatilite, 2),
            "20G Ort.": round(sma_20, 2),
            "50G Ort.": round(sma_50, 2),
            "Teknik Görünüm": trend,
        })

    df = pd.DataFrame(sonuclar)
    df.to_csv("piyasa_raporu.csv", index=False, encoding="utf-8-sig")

    guncelleme = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    tablo_md = df.to_markdown(index=False)

    readme_icerik = f"""# 📈 Otomatik Makroekonomi & Piyasa Takip Panosu

Bu proje; **Python (`pandas`, `numpy`, `yfinance`)** ve **GitHub Actions** kullanılarak oluşturulmuş tam otomatik bir finansal veri analizi ve raporlama sistemidir.

Bot, her iş günü piyasa verilerini otomatik çekerek **1 yıllık kümülatif getiri**, **yıllıklandırılmış oynaklık (risk)** ve **20/50 günlük hareketli ortalama trendlerini** hesaplayıp aşağıdaki yönetici özetini günceller.

### 📊 Güncel Piyasa Özeti
*Son otomatik güncelleme: **{guncelleme}***

{tablo_md}

---

### ⚙️ Mimari ve Kullanılan Teknolojiler
- **Veri Çekme & İşleme:** `yfinance`, `pandas`, `numpy`
- **Otomasyon (CI/CD):** GitHub Actions (`cron` zamanlayıcı ile günlük otomatik çalışma ve otomatik commit)
- **Çıktılar:** Otomatik güncellenen `README.md` özet tablosu ve `piyasa_raporu.csv` veri seti
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_icerik)


if __name__ == "__main__":
    piyasa_analizi_yap()
    