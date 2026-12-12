from datetime import datetime, timezone, timedelta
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

    guncelleme = datetime.now(timezone(timedelta(hours=3))).strftime("%d.%m.%Y %H:%M TSİ")
    tablo_md = df.to_markdown(index=False)

    # 1. GitHub README.md guncellemesi
    readme_icerik = f"""# 📈 Otomatik Makroekonomi & Piyasa Takip Panosu

🌐 **Canlı Web Dashboard:** [https://mehmetaltunboga328-spec.github.io/makro-piyasa-takip/](https://mehmetaltunboga328-spec.github.io/makro-piyasa-takip/)

Bu proje; **Python (`pandas`, `numpy`, `yfinance`)** ve **GitHub Actions** kullanılarak oluşturulmuş tam otomatik bir finansal veri analizi ve raporlama sistemidir.

### 📊 Güncel Piyasa Özeti
*Son otomatik güncelleme: **{guncelleme}***

{tablo_md}
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_icerik)

    # 2. Canli Web Sitesi (index.html) uretimi
    satirlar_html = ""
    for row in sonuclar:
        getiri = row["1 Yıllık Getiri (%)"]
        getiri_sinif = "pos" if getiri >= 0 else "neg"
        getiri_yazi = f"+%{getiri}" if getiri >= 0 else f"%{getiri}"

        trend_yazi = row["Teknik Görünüm"]
        if "Boğa" in trend_yazi:
            badge_sinif = "bull"
        elif "Ayı" in trend_yazi:
            badge_sinif = "bear"
        else:
            badge_sinif = "neutral"

        satirlar_html += f"""
        <tr>
          <td><strong>{row['Varlık']}</strong><br><span class="ticker">{row['Sembol']}</span></td>
          <td class="num">{row['Son Fiyat']:,.2f}</td>
          <td class="num {getiri_sinif}">{getiri_yazi}</td>
          <td class="num">%{row['Yıllık Volatilite (%)']}</td>
          <td class="num">{row['20G Ort.']:,.2f}</td>
          <td class="num">{row['50G Ort.']:,.2f}</td>
          <td><span class="status {badge_sinif}">{trend_yazi}</span></td>
        </tr>
        """

    html_icerik = f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Makroekonomi & Piyasa Takip Panosu | Mehmet Altunboğa</title>
  <style>
    :root {{
      --bg: #0b1120;
      --card: #111827;
      --border: #1f2937;
      --text: #f3f4f6;
      --muted: #9ca3af;
      --accent: #10b981;
      --red: #ef4444;
      --yellow: #f59e0b;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    body {{ background: var(--bg); color: var(--text); padding: 2rem 1rem; line-height: 1.6; }}
    .container {{ max-width: 1050px; margin: 0 auto; }}
    .top-bar {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem; margin-bottom: 1.5rem; }}
    .back-link {{ color: var(--accent); text-decoration: none; font-size: 0.9rem; font-weight: 600; }}
    .update-badge {{ background: rgba(16, 185, 129, 0.12); border: 1px solid rgba(16, 185, 129, 0.3); color: var(--accent); padding: 0.35rem 0.85rem; border-radius: 999px; font-size: 0.8rem; }}
    h1 {{ font-size: 1.9rem; margin-bottom: 0.4rem; }}
    .subtitle {{ color: var(--muted); margin-bottom: 2rem; font-size: 0.98rem; }}
    .table-card {{ background: var(--card); border: 1px solid var(--border); border-radius: 14px; overflow-x: auto; box-shadow: 0 10px 30px rgba(0,0,0,0.3); }}
    table {{ width: 100%; border-collapse: collapse; text-align: left; }}
    th {{ background: #0f172a; color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; padding: 1rem; border-bottom: 1px solid var(--border); }}
    td {{ padding: 1rem; border-bottom: 1px solid var(--border); font-size: 0.95rem; }}
    tr:last-child td {{ border-bottom: none; }}
    tr:hover td {{ background: rgba(255,255,255,0.02); }}
    .ticker {{ font-size: 0.78rem; color: var(--muted); }}
    .num {{ font-variant-numeric: tabular-nums; font-weight: 500; }}
    .pos {{ color: var(--accent); font-weight: 700; }}
    .neg {{ color: var(--red); font-weight: 700; }}
    .status {{ padding: 0.3rem 0.7rem; border-radius: 999px; font-size: 0.8rem; font-weight: 600; display: inline-block; }}
    .bull {{ background: rgba(16, 185, 129, 0.15); color: var(--accent); }}
    .bear {{ background: rgba(239, 68, 68, 0.15); color: var(--red); }}
    .neutral {{ background: rgba(245, 158, 11, 0.15); color: var(--yellow); }}
    .footer {{ margin-top: 2rem; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 1rem; color: var(--muted); font-size: 0.85rem; }}
    .footer a {{ color: var(--text); }}
  </style>
</head>
<body>
  <div class="container">
    <div class="top-bar">
      <a href="https://mehmetaltunboga328-spec.github.io/" class="back-link">← Mehmet Altunboğa Portfolyo</a>
      <span class="update-badge">● Son Otomatik Güncelleme: {guncelleme}</span>
    </div>
    <h1>📈 Otomatik Makroekonomi & Piyasa Takip Panosu</h1>
    <p class="subtitle">Python (pandas, numpy, yfinance) ve GitHub Actions tarafından hafta içi her gün otomatik hesaplanan piyasa özeti.</p>
    <div class="table-card">
      <table>
        <thead>
          <tr>
            <th>Varlık</th>
            <th>Son Fiyat</th>
            <th>1 Yıllık Getiri</th>
            <th>Yıllık Volatilite</th>
            <th>20G Ort.</th>
            <th>50G Ort.</th>
            <th>Teknik Görünüm</th>
          </tr>
        </thead>
        <tbody>
          {satirlar_html}
        </tbody>
      </table>
    </div>
    <div class="footer">
      <span>Veri Kaynağı: Yahoo Finance API • Otomasyon: GitHub Actions</span>
      <span><a href="https://github.com/mehmetaltunboga328-spec/makro-piyasa-takip" target="_blank">GitHub Kaynak Kodu & CSV İndir →</a></span>
    </div>
  </div>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_icerik)


if __name__ == "__main__":
    piyasa_analizi_yap()
