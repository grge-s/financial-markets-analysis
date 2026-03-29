# Financial Markets Analysis — Tech Stocks & Macro Data (2020–2025)

**Analyst:** George Shaheen
**Date:** November 2025

---

## 📋 Project Overview

A comprehensive financial analysis dataset and framework covering US tech stock performance alongside key macroeconomic indicators from January 2020 to December 2025. The project explores the relationship between Federal Reserve policy decisions and tech stock performance — a **Fed-First, China-Amplified** investment strategy framework.

**Stocks covered:** AAPL (Apple), GOOGL (Google/Alphabet), NVDA (NVIDIA)

---

## 🛠️ Tools & Technologies

- **Python** — pandas, yfinance, pandas-datareader, requests
- **Data Sources** — Yahoo Finance, FRED (Federal Reserve Economic Data), MacroTrends
- **Emerging Markets** — ETF data for BVSP, EEM, EWZ, INDA, MCHI, VWO

---

## 📂 Dataset Overview

### Stock Price Data
- **Source:** Yahoo Finance (yfinance)
- **Coverage:** 1,465 trading days × 3 stocks = 4,395 records
- **Fields:** Date, Ticker, Open, High, Low, Close, Volume, Adj Close

### Macroeconomic Indicators (via FRED)

| Indicator | Frequency | Records |
|-----------|-----------|---------|
| Fed Funds Rate | Monthly | 69 |
| CPI (Consumer Price Index) | Monthly | 69 |
| PCE | Monthly | 68 |
| Core PCE (Fed's preferred gauge) | Monthly | 68 |
| Yield Curve (10Y–2Y spread) | Daily | 1,522 |
| Unemployment Rate | Monthly | 68 |
| Fed Balance Sheet | Weekly | 305 |

### Fed Policy Events
- 7 major QE/QT events (2020–2025)
- 15 key FOMC meetings with rate decisions and statement tones

### Earnings Data
- Quarterly EPS estimates, reported EPS, and surprise % for all 3 stocks (2020–2025)

### Emerging Markets (Bonus Dataset)
- ETF performance data for Brazil (EWZ), China (MCHI), India (INDA), and broader EM (EEM, VWO)

---

## 📁 Repository Structure

```
financial-markets-analysis/
├── Code/
│   ├── collect_stock_data.py          # Stock price collection (yfinance)
│   ├── collect_earnings_data.py       # Earnings data collection
│   ├── collect_macro_data.py          # Macro indicators (FRED)
│   ├── collect_google_trends.py       # Google Trends data
│   └── collect_additional_data.py     # Supplementary data
├── Master_Analysis_Dataset_2020_2025/
│   ├── Data_Wide_Format/              # One row per date
│   ├── Data_Long_Format/              # One row per stock per date
│   ├── Data_Separate_Files/           # Individual CSVs per data type
│   ├── Collection_Scripts/            # All data collection scripts
│   ├── README.md                      # Dataset documentation
│   ├── DATASET_SUMMARY.txt
│   └── DATA_VALIDATION_REPORT.md
├── Emerging markets/                  # EM ETF data and analysis
├── .gitignore
└── README.md
```

---

## 📊 Dataset Formats

The master dataset is provided in three formats:

**Long Format** (`Master_Dataset_Long_Format.csv`) — 4,395 rows × 36 columns
Best for: time series analysis, filtering by ticker, panel data

**Wide Format** (`Master_Dataset_Wide_Format.csv`) — 1,465 rows × 26 columns
Best for: cross-stock correlations, market-wide visualisation

**Separate Files** (`Data_Separate_Files/`) — 12 individual CSVs
Best for: selective loading, modular analysis, memory efficiency

---

## ⚙️ How to Run

**Install dependencies:**
```bash
pip install pandas yfinance pandas-datareader requests
```

**Collect all data:**
```bash
cd Master_Analysis_Dataset_2020_2025/Collection_Scripts/Master_Script
python collect_all_data.py
```

**Load the dataset:**
```python
import pandas as pd

# Long format (recommended for most analyses)
df = pd.read_csv('Master_Analysis_Dataset_2020_2025/Data_Long_Format/Master_Dataset_Long_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])
```

---

## 💡 Analysis Ideas

- **QE/QT Impact:** How do stock returns compare during quantitative easing vs. tightening?
- **FOMC Reaction:** Average stock returns on Federal Open Market Committee meeting days
- **Earnings Surprise Drift:** Post-earnings announcement drift for tech stocks
- **Inflation Sensitivity:** Tech stock performance vs. CPI/PCE changes
- **Yield Curve Inversion:** Tech behaviour during yield curve inversions (2022–2023)

---

## ✅ Data Quality

| Dataset | Completeness |
|---------|-------------|
| Stock Prices | 100% |
| Earnings | 97.2% |
| Quarterly Financials | 75.0% |
| Macro Indicators (FRED) | 100% |

Last audit: November 2025. Full validation report: `DATA_VALIDATION_REPORT.md`

---

## 📜 Disclaimer

This dataset is for educational and research purposes only. **Not financial advice.**

Data sources:
- Yahoo Finance — subject to their [Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- FRED data — public domain, Federal Reserve Economic Data
- MacroTrends — publicly available financial information
