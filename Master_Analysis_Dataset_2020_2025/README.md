# Master Analysis Dataset (2020-2025)
## Fed-First, China-Amplified Tech Investment Strategy

**Generated:** November 3, 2025
**Date Range:** January 1, 2020 - December 31, 2025
**Stocks Covered:** AAPL (Apple), GOOGL (Google/Alphabet), NVDA (NVIDIA)

---

## 📁 Folder Structure

```
Master_Analysis_Dataset_2020_2025/
├── README.md                          # This file
├── DATASET_SUMMARY.txt                 # Quick summary statistics
├── create_merged_datasets.py           # Script to regenerate merged datasets
│
├── Data_Wide_Format/                   # One row per date, stocks as columns
│   └── Master_Dataset_Wide_Format.csv  (1,465 rows × 26 columns)
│
├── Data_Long_Format/                   # Multiple rows per date (one per stock)
│   └── Master_Dataset_Long_Format.csv  (4,395 rows × 36 columns)
│
├── Data_Separate_Files/                # Individual CSV files for each data type
│   ├── Stock_Prices_2020_2025.csv      # Daily stock prices
│   ├── Earnings_2020_2025.csv          # Quarterly earnings
│   ├── Quarterly_Financials_2020_2025.csv  # Quarterly financials
│   ├── Fed_Funds_Rate_2020_2025.csv    # Fed Funds Rate
│   ├── CPI_2020_2025.csv               # Consumer Price Index
│   ├── PCE_2020_2025.csv               # Personal Consumption Expenditures
│   ├── Core_PCE_2020_2025.csv          # Core PCE (Fed's preferred inflation gauge)
│   ├── Yield_Curve_2020_2025.csv       # 10Y-2Y Treasury spread
│   ├── Unemployment_Rate_2020_2025.csv # Unemployment rate
│   ├── Fed_Balance_Sheet_2020_2025.csv # Fed's total assets
│   ├── QE_QT_Events_2020_2025.csv      # Quantitative Easing/Tightening events
│   └── FOMC_Meetings_2020_2025.csv     # Federal Open Market Committee meetings
│
└── Collection_Scripts/
    ├── Individual_Scripts/             # Individual data collection scripts
    │   ├── collect_stock_prices.py     # Collect stock prices (yfinance)
    │   ├── collect_earnings.py         # Collect earnings data (yfinance)
    │   ├── collect_financials.py       # Collect quarterly financials (MacroTrends)
    │   └── collect_macro_data.py       # Collect macro indicators (FRED)
    │
    └── Master_Script/                  # All-in-one collection script
        └── collect_all_data.py         # Collect all data in one run
```

---

## 📊 Dataset Overview

### **Stock Price Data**
- **Source:** Yahoo Finance (via yfinance)
- **Frequency:** Daily
- **Records:** 4,395 (1,465 trading days × 3 stocks)
- **Columns:** Date, Ticker, Company, Open, High, Low, Close, Volume, Adj Close
- **Coverage:**
  - AAPL: 1,465 days (2020-01-02 to 2025-10-29)
  - GOOGL: 1,465 days (2020-01-02 to 2025-10-29)
  - NVDA: 1,465 days (2020-01-02 to 2025-10-29)

### **Earnings Data**
- **Source:** Yahoo Finance (via yfinance)
- **Frequency:** Quarterly
- **Records:** 72 earnings events (24 per stock)
- **Columns:** Ticker, Company, Earnings_Date, EPS_Estimate, Reported_EPS, Surprise_Pct
- **Coverage:**
  - AAPL: 24 quarters (Q1 2020 - Q3 2025)
  - GOOGL: 24 quarters (Q1 2020 - Q4 2025)
  - NVDA: 24 quarters (Q4 2019 - Q3 2025)

### **Quarterly Financial Data**
- **Source:** MacroTrends
- **Frequency:** Quarterly
- **Records:** 68 quarterly statements (22-23 per stock)
- **Columns:** Date, Ticker, Company, Total_Revenue, Gross_Profit, Operating_Income, Net_Income, EBITDA
- **Coverage:**
  - AAPL: 22 quarters (Q1 2020 - Q2 2025)
  - GOOGL: 23 quarters (Q1 2020 - Q3 2025)
  - NVDA: 23 quarters (Q1 2020 - Q3 2025)
- **Data Completeness:** 99.3% (all metrics 100% except 1 missing EBITDA value)

### **Macro Economic Indicators**
- **Source:** Federal Reserve Economic Data (FRED)
- **Frequency:** Varies by indicator (monthly for most, daily for yield curve)
- **Indicators:**
  1. **Fed Funds Rate** (FEDFUNDS) - 69 monthly records
  2. **CPI** (CPIAUCSL) - 69 monthly records
  3. **PCE** (PCEPI) - 68 monthly records
  4. **Core PCE** (PCEPILFE) - 68 monthly records (Fed's preferred inflation measure)
  5. **Yield Curve** (T10Y2Y) - 1,522 daily records (10Y-2Y spread)
  6. **Unemployment Rate** (UNRATE) - 68 monthly records
  7. **Fed Balance Sheet** (WALCL) - 305 weekly records

### **Fed Policy Events**
- **QE/QT Events:** 7 major policy events (2020-2025)
  - COVID-19 Emergency QE (March 2020)
  - Unlimited Asset Purchases (March 2020)
  - Taper Announcement (November 2021)
  - First Rate Hike (March 2022)
  - Balance Sheet Runoff (June 2022)
  - Rate Hike Pause Signals (May 2023)
  - 50bps Rate Cut (September 2024)

- **FOMC Meetings:** 15 key meetings with rate decisions
  - Includes rate decision, basis point change, new rate, statement tone, key events

---

## 🎯 Dataset Formats

### **1. Long Format** (`Data_Long_Format/Master_Dataset_Long_Format.csv`)

**Structure:** One row per stock per trading day

**Best for:**
- Time series analysis by stock
- Company-specific analysis
- Filtering by ticker
- Panel data analysis

**Dimensions:** 4,395 rows × 36 columns

**Key Columns:**
- Stock data: Date, Ticker, Company, Open, High, Low, Close, Volume, Adj Close
- Earnings: EPS_Estimate, Reported_EPS, Surprise_Pct (populated on earnings dates)
- Financials: Total_Revenue, Gross_Profit, Operating_Income, Net_Income, EBITDA (populated quarterly)
- Macro: Fed_Funds_Rate, CPI, PCE, Core_PCE, Yield_Curve, Unemployment, Fed_Balance_Sheet

**Example:**
```csv
Date,Ticker,Company,Close,Fed_Funds_Rate,CPI,Core_PCE,...
2020-01-02,AAPL,Apple,75.09,1.55,257.97,109.55,...
2020-01-02,GOOGL,Google,67.42,1.55,257.97,109.55,...
2020-01-02,NVDA,NVIDIA,59.31,1.55,257.97,109.55,...
```

---

### **2. Wide Format** (`Data_Wide_Format/Master_Dataset_Wide_Format.csv`)

**Structure:** One row per trading day, stocks as separate columns

**Best for:**
- Cross-stock comparisons
- Correlation analysis
- Market-wide analysis
- Quick visualization of all stocks

**Dimensions:** 1,465 rows × 26 columns

**Key Columns:**
- Date
- AAPL_Open, AAPL_High, AAPL_Low, AAPL_Close, AAPL_Volume, AAPL_Adj_Close
- GOOGL_Open, GOOGL_High, GOOGL_Low, GOOGL_Close, GOOGL_Volume, GOOGL_Adj_Close
- NVDA_Open, NVDA_High, NVDA_Low, NVDA_Close, NVDA_Volume, NVDA_Adj_Close
- Fed_Funds_Rate, CPI, PCE, Core_PCE, Yield_Curve, Unemployment, Fed_Balance_Sheet

**Example:**
```csv
Date,AAPL_Close,GOOGL_Close,NVDA_Close,Fed_Funds_Rate,CPI,...
2020-01-02,75.09,67.42,59.31,1.55,257.97,...
```

---

### **3. Separate Files** (`Data_Separate_Files/`)

**Structure:** Individual CSV files for each data type

**Best for:**
- Selective data loading (only load what you need)
- Sharing specific datasets
- Modular analysis
- Memory efficiency

**Files:**
1. `Stock_Prices_2020_2025.csv` - Daily stock prices
2. `Earnings_2020_2025.csv` - Quarterly earnings events
3. `Quarterly_Financials_2020_2025.csv` - Quarterly income statement metrics
4. `Fed_Funds_Rate_2020_2025.csv` - Target federal funds rate
5. `CPI_2020_2025.csv` - Consumer Price Index
6. `PCE_2020_2025.csv` - Personal Consumption Expenditures
7. `Core_PCE_2020_2025.csv` - Core PCE (excludes food & energy)
8. `Yield_Curve_2020_2025.csv` - 10-Year minus 2-Year Treasury spread
9. `Unemployment_Rate_2020_2025.csv` - U.S. unemployment rate
10. `Fed_Balance_Sheet_2020_2025.csv` - Fed's total assets
11. `QE_QT_Events_2020_2025.csv` - Major Fed policy events
12. `FOMC_Meetings_2020_2025.csv` - FOMC meeting outcomes

---

## 🔧 How to Use

### **Quick Start: Load a Dataset**

```python
import pandas as pd

# Option 1: Load long format (best for most analyses)
df = pd.read_csv('Data_Long_Format/Master_Dataset_Long_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Option 2: Load wide format (best for correlations)
df_wide = pd.read_csv('Data_Wide_Format/Master_Dataset_Wide_Format.csv')
df_wide['Date'] = pd.to_datetime(df_wide['Date'])

# Option 3: Load individual files
stocks = pd.read_csv('Data_Separate_Files/Stock_Prices_2020_2025.csv')
earnings = pd.read_csv('Data_Separate_Files/Earnings_2020_2025.csv')
financials = pd.read_csv('Data_Separate_Files/Quarterly_Financials_2020_2025.csv')
```

### **Example Analyses**

#### **1. Stock Returns Around Fed Meetings**

```python
import pandas as pd

# Load data
df = pd.read_csv('Data_Long_Format/Master_Dataset_Long_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

fomc = pd.read_csv('Data_Separate_Files/FOMC_Meetings_2020_2025.csv')
fomc['Date'] = pd.to_datetime(fomc['Date'])

# Calculate 5-day returns around each FOMC meeting
for ticker in ['AAPL', 'GOOGL', 'NVDA']:
    ticker_df = df[df['Ticker'] == ticker].copy()

    for idx, meeting in fomc.iterrows():
        meeting_date = meeting['Date']

        # Get prices 5 days before and after
        window = ticker_df[
            (ticker_df['Date'] >= meeting_date - pd.Timedelta(days=5)) &
            (ticker_df['Date'] <= meeting_date + pd.Timedelta(days=5))
        ]

        if len(window) > 0:
            price_before = window.iloc[0]['Close']
            price_after = window.iloc[-1]['Close']
            return_pct = ((price_after - price_before) / price_before) * 100

            print(f"{ticker} @ {meeting_date.date()}: {return_pct:.2f}%")
```

#### **2. Earnings Surprise Impact**

```python
import pandas as pd

# Load earnings data
earnings = pd.read_csv('Data_Separate_Files/Earnings_2020_2025.csv')
earnings['Date'] = pd.to_datetime(earnings['Earnings_Date'])

# Load stock prices
stocks = pd.read_csv('Data_Separate_Files/Stock_Prices_2020_2025.csv')
stocks['Date'] = pd.to_datetime(stocks['Date'])

# Analyze post-earnings returns
for _, event in earnings.iterrows():
    ticker = event['Ticker']
    surprise = event['Surprise_Pct']
    date = event['Date']

    # Get stock price on earnings date and 5 days later
    ticker_stocks = stocks[stocks['Ticker'] == ticker]

    # Calculate return
    # ... (implementation)
```

#### **3. Correlation with Fed Balance Sheet**

```python
import pandas as pd

# Load wide format data
df = pd.read_csv('Data_Wide_Format/Master_Dataset_Wide_Format.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Calculate correlation
corr_aapl = df[['AAPL_Close', 'Fed_Balance_Sheet']].corr()
corr_googl = df[['GOOGL_Close', 'Fed_Balance_Sheet']].corr()
corr_nvda = df[['NVDA_Close', 'Fed_Balance_Sheet']].corr()

print(f"AAPL correlation with Fed Balance Sheet: {corr_aapl.iloc[0,1]:.3f}")
print(f"GOOGL correlation with Fed Balance Sheet: {corr_googl.iloc[0,1]:.3f}")
print(f"NVDA correlation with Fed Balance Sheet: {corr_nvda.iloc[0,1]:.3f}")
```

---

## 📦 Data Collection Scripts

### **Collect All Data (Recommended)**

Run the master script to collect all data in one go:

```bash
cd Collection_Scripts/Master_Script
python collect_all_data.py
```

**Duration:** ~5 minutes
**Output:** All 12 CSV files

---

### **Collect Individual Datasets**

Run individual scripts if you only need specific data:

```bash
cd Collection_Scripts/Individual_Scripts

# Collect stock prices only (~30 seconds)
python collect_stock_prices.py

# Collect earnings only (~20 seconds)
python collect_earnings.py

# Collect quarterly financials only (~1 minute)
python collect_financials.py

# Collect macro data only (~1 minute)
python collect_macro_data.py
```

---

### **Regenerate Merged Datasets**

If you've updated the separate files and want to regenerate the wide/long formats:

```bash
python create_merged_datasets.py
```

---

## 📚 Data Sources & Attribution

| Data Type | Source | API/Library | License |
|-----------|--------|-------------|---------|
| Stock Prices | Yahoo Finance | yfinance | Public API |
| Earnings | Yahoo Finance | yfinance | Public API |
| Quarterly Financials | MacroTrends | Web scraping | Public data |
| Macro Indicators | FRED | pandas_datareader | Public API |
| Fed Events | Manual compilation | N/A | Public information |

**Disclaimer:** This dataset is for educational and research purposes only. Not financial advice.

---

## 🔄 Data Update Instructions

### **To update with latest data:**

1. **Update date ranges** in scripts:
   ```python
   # In collect_all_data.py
   START_DATE = '2020-01-01'
   END_DATE = '2026-12-31'  # Update this
   ```

2. **Run master collection script:**
   ```bash
   cd Collection_Scripts/Master_Script
   python collect_all_data.py
   ```

3. **Regenerate merged datasets:**
   ```bash
   cd ../..
   python create_merged_datasets.py
   ```

4. **Verify data:**
   - Check `DATASET_SUMMARY.txt` for record counts
   - Verify date ranges match expected periods

---

## ⚙️ Requirements

```bash
pip install pandas yfinance pandas-datareader requests
```

**Python version:** 3.7+

**Dependencies:**
- `pandas` - Data manipulation
- `yfinance` - Yahoo Finance API
- `pandas-datareader` - FRED API
- `requests` - Web scraping (MacroTrends)

---

## 📊 Data Quality Notes

### ✅ **Data Quality Status: VERIFIED CLEAN**

**Last Audit:** November 3, 2025
**Status:** All datasets audited, cleaned, and verified
**Report:** See `DATA_VALIDATION_REPORT.md` for full details

### **Completeness:**
- **Stock Prices:** 100% complete (4,395 records, all 3 stocks)
- **Earnings:** 97.2% coverage (70 events merged successfully)
- **Financials:** 75.0% coverage (51 quarters merged)
- **Macro Indicators:** 100% complete from FRED (forward-filled for daily frequency)

### **Known Limitations:**
1. **Stock prices:** Only includes regular trading days (excludes weekends, holidays)
2. **Earnings:** yfinance provides ~5-6 years of historical earnings
3. **Financials:** MacroTrends provides ~10 years of quarterly data (2014-2025)
4. **Macro data:** Monthly frequency for most indicators (except yield curve which is daily)
5. **Forward-fill:** Macro indicators are forward-filled to match daily stock prices in long format
6. **Earnings dates:** Have timestamps (after-market reporting times) - use `dt.normalize()` when merging

### **Data Validation:**
- ✅ All dates are in YYYY-MM-DD format
- ✅ All numeric values validated (no text in numeric columns)
- ✅ Timezone-aware timestamps converted to timezone-naive
- ✅ No duplicate records for (Ticker, Date) combinations
- ✅ No duplicate columns in any dataset
- ✅ All three tickers have equal trading days (1,465 each)
- ✅ Earnings/financials merge correctly with date normalization

### **Issues Resolved:**
1. ✅ **Stock_Prices duplicate columns** - Fixed (21 → 9 columns)
2. ✅ **Earnings not merging** - Fixed with date normalization
3. ✅ **Long Format duplicates** - Fixed by regenerating from clean source

**For detailed audit results and resolution steps, see:** `DATA_VALIDATION_REPORT.md`

---

## 💡 Analysis Ideas

### **Fed-First Strategy:**
1. **QE/QT Impact:** Analyze stock returns during quantitative easing vs. tightening periods
2. **Rate Hike Cycles:** Measure tech stock performance during Fed hiking cycles
3. **FOMC Reaction:** Calculate average stock returns on FOMC meeting days
4. **Balance Sheet Correlation:** Correlate Fed balance sheet changes with stock prices

### **Earnings Analysis:**
1. **Earnings Surprise Drift:** Test for post-earnings announcement drift
2. **Beat Rate:** Calculate percentage of earnings beats vs. misses
3. **Surprise Magnitude:** Analyze relationship between surprise % and stock returns
4. **Fed Meeting Proximity:** Compare earnings reactions near vs. far from FOMC meetings

### **Macro Relationships:**
1. **Inflation Sensitivity:** Analyze stock performance vs. CPI/PCE changes
2. **Yield Curve Inversion:** Study tech stock behavior during yield curve inversions
3. **Unemployment Trends:** Correlate unemployment changes with stock performance
4. **Multi-Factor Model:** Build regression model with Fed Funds, CPI, Yield Curve as factors

---

## 📞 Support

**Issues or Questions?**
- Check `DATASET_SUMMARY.txt` for quick statistics
- Review collection scripts for data source details
- Verify date ranges match your analysis period

**Need to extend data?**
- Modify date ranges in collection scripts
- Re-run `collect_all_data.py`
- Regenerate merged datasets with `create_merged_datasets.py`

---

## 📝 Version History

- **v1.0** (2025-11-03): Initial release
  - 2020-2025 data coverage
  - 3 stocks (AAPL, GOOGL, NVDA)
  - 3 dataset formats (wide, long, separate)
  - 12 data files
  - 4 collection scripts

---

## 📜 License

This dataset compilation is provided "as-is" for educational and research purposes.

**Data sources:**
- Yahoo Finance data subject to their [Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- FRED data is public domain from Federal Reserve Economic Data
- MacroTrends data is publicly available financial information

**Not financial advice.** This dataset is for educational analysis only.

---

**Generated with ❤️ for VP Analytics Meeting**
*Fed-First, China-Amplified Tech Investment Strategy*
