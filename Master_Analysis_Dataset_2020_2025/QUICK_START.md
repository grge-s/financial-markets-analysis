# Quick Start Guide
## Master Analysis Dataset (2020-2025)

**5-Minute Guide to Get Started**

---

## 📊 What's Inside?

This folder contains **complete 2020-2025 data** for your Fed-First Tech Analysis:

✅ **3 Stocks:** AAPL, GOOGL, NVDA
✅ **Daily stock prices:** 1,465 trading days
✅ **Quarterly earnings:** 72 events
✅ **Quarterly financials:** 68 statements
✅ **Macro indicators:** 7 Fed/economic indicators
✅ **Fed events:** QE/QT events + FOMC meetings

---

## 🚀 Pick Your Format

### **Option 1: Long Format (Recommended for Most Analyses)**

**File:** `Data_Long_Format/Master_Dataset_Long_Format.csv`

**Structure:** One row per stock per day (4,395 rows)

**Use when:** You want to analyze individual stocks, filter by ticker, or do time series analysis

```python
import pandas as pd

df = pd.read_csv('Data_Long_Format/Master_Dataset_Long_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Filter by stock
aapl = df[df['Ticker'] == 'AAPL']

# Filter by date range
recent = df[df['Date'] >= '2024-01-01']

# Analyze earnings surprises
earnings_days = df[df['Reported_EPS'].notna()]
```

---

### **Option 2: Wide Format (Best for Correlations)**

**File:** `Data_Wide_Format/Master_Dataset_Wide_Format.csv`

**Structure:** One row per day, all stocks as columns (1,465 rows)

**Use when:** You want to compare stocks, calculate correlations, or visualize all stocks together

```python
import pandas as pd

df = pd.read_csv('Data_Wide_Format/Master_Dataset_Wide_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Compare closing prices
df[['Date', 'AAPL_Close', 'GOOGL_Close', 'NVDA_Close']].plot(x='Date')

# Calculate correlation
corr = df[['AAPL_Close', 'GOOGL_Close', 'NVDA_Close']].corr()
```

---

### **Option 3: Separate Files (Best for Selective Loading)**

**Folder:** `Data_Separate_Files/`

**Structure:** 12 individual CSV files

**Use when:** You only need specific data types or want memory efficiency

```python
import pandas as pd

# Load only what you need
stocks = pd.read_csv('Data_Separate_Files/Stock_Prices_2020_2025.csv')
earnings = pd.read_csv('Data_Separate_Files/Earnings_2020_2025.csv')
fomc = pd.read_csv('Data_Separate_Files/FOMC_Meetings_2020_2025.csv')
```

---

## 💡 Quick Analysis Examples

### **1. Stock Returns During Fed Hiking Cycle**

```python
import pandas as pd

# Load data
df = pd.read_csv('Data_Long_Format/Master_Dataset_Long_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Filter to 2022 (aggressive hiking)
hiking_period = df[(df['Date'] >= '2022-03-01') & (df['Date'] <= '2023-07-31')]

# Calculate returns by stock
for ticker in ['AAPL', 'GOOGL', 'NVDA']:
    ticker_df = hiking_period[hiking_period['Ticker'] == ticker]
    start_price = ticker_df.iloc[0]['Close']
    end_price = ticker_df.iloc[-1]['Close']
    return_pct = ((end_price - start_price) / start_price) * 100
    print(f"{ticker}: {return_pct:.1f}%")
```

---

### **2. Average Earnings Surprise by Stock**

```python
import pandas as pd

# Load earnings
earnings = pd.read_csv('Data_Separate_Files/Earnings_2020_2025.csv')

# Calculate average surprise by stock
avg_surprise = earnings.groupby('Ticker')['Surprise_Pct'].mean()
print(avg_surprise)
```

---

### **3. Correlation with Fed Balance Sheet**

```python
import pandas as pd

# Load wide format
df = pd.read_csv('Data_Wide_Format/Master_Dataset_Wide_Format.csv')

# Calculate correlation
print("Correlation with Fed Balance Sheet:")
print(f"AAPL: {df['AAPL_Close'].corr(df['Fed_Balance_Sheet']):.3f}")
print(f"GOOGL: {df['GOOGL_Close'].corr(df['Fed_Balance_Sheet']):.3f}")
print(f"NVDA: {df['NVDA_Close'].corr(df['Fed_Balance_Sheet']):.3f}")
```

---

## 📁 File Reference

| File | Records | Description |
|------|---------|-------------|
| **Master_Dataset_Long_Format.csv** | 4,395 | All data, one row per stock per day |
| **Master_Dataset_Wide_Format.csv** | 1,465 | All data, one row per day |
| **Stock_Prices_2020_2025.csv** | 4,395 | Daily OHLCV data |
| **Earnings_2020_2025.csv** | 72 | Quarterly earnings surprises |
| **Quarterly_Financials_2020_2025.csv** | 68 | Revenue, profit, EBITDA |
| **Fed_Funds_Rate_2020_2025.csv** | 69 | Target Fed Funds Rate |
| **CPI_2020_2025.csv** | 69 | Consumer Price Index |
| **Core_PCE_2020_2025.csv** | 68 | Fed's preferred inflation gauge |
| **Yield_Curve_2020_2025.csv** | 1,522 | 10Y-2Y Treasury spread |
| **Fed_Balance_Sheet_2020_2025.csv** | 305 | Fed's total assets |
| **QE_QT_Events_2020_2025.csv** | 7 | Major Fed policy events |
| **FOMC_Meetings_2020_2025.csv** | 15 | Key FOMC decisions |

---

## 🔄 Need to Update Data?

**Run the master collection script:**

```bash
cd Collection_Scripts/Master_Script
python collect_all_data.py
```

**Duration:** ~5 minutes
**Updates:** All 12 CSV files with latest data

---

## 📚 More Information

- **README.md** - Complete documentation
- **DATASET_SUMMARY.txt** - Quick statistics
- **Collection_Scripts/** - Scripts to regenerate data

---

## ⚡ TL;DR

1. **Most common use case:** Load `Data_Long_Format/Master_Dataset_Long_Format.csv`
2. **Filter by stock:** `df[df['Ticker'] == 'AAPL']`
3. **Filter by date:** `df[df['Date'] >= '2024-01-01']`
4. **Analyze earnings:** `df[df['Reported_EPS'].notna()]`
5. **Check macro context:** Use `Fed_Funds_Rate`, `CPI`, `Yield_Curve` columns

**Ready to analyze!** 🎉
