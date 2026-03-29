# Emerging Markets Data Collection - README
**VP Analytics Employer Project**

**Collected by:** George
**Date:** 21 October 2025
**Purpose:** Explore how emerging markets dynamics affect NVIDIA, Apple, and Google earnings strategies

---

## 📁 Folder Contents

### Data Files (CSV Format)

**Emerging Markets ETFs (Clean Format):**
- `EM_EEM_clean.csv` - iShares MSCI Emerging Markets ETF (Broad EM exposure)
- `EM_VWO_clean.csv` - Vanguard FTSE Emerging Markets ETF (Alternative broad EM)
- `EM_MCHI_clean.csv` - iShares MSCI China ETF (China-specific exposure)
- `EM_INDA_clean.csv` - iShares MSCI India ETF (India-specific exposure)
- `EM_EWZ_clean.csv` - iShares MSCI Brazil ETF (Brazil-specific exposure)

**Additional Indices (Original Format):**
- `EM_000001_SS_2020_2025.csv` - Shanghai Composite Index
- `EM_BVSP_2020_2025.csv` - Bovespa Brazil Index
- `EM_NSEI_2020_2025.csv` - NIFTY 50 India Index

**Analysis Results:**
- `EM_Stock_Correlations.csv` - Correlation matrix (to be completed)
- `EM_Volatility_Analysis.csv` - Annualized volatility comparison

**Documentation:**
- `EM_Impact_Analysis.md` - Full 13-page research report
- `EM_Integration_Proposal.md` - Team proposal document
- `README.md` - This file
- `collect_em_data.py` - Python script to reproduce data collection

---

## 📊 Data Specifications

### Time Period
- **Start Date:** 1 January 2020
- **End Date:** 21 October 2025
- **Frequency:** Daily
- **Trading Days:** ~1,400-1,460 observations per index

### Data Fields (All CSV Files)

```
Date          - Trading date (YYYY-MM-DD format)
Open          - Opening price (USD)
High          - Daily high price (USD)
Low           - Daily low price (USD)
Close         - Closing price (USD) - PRIMARY FIELD FOR ANALYSIS
Volume        - Trading volume (shares)
```

**Note:** Row 2 in some files contains ticker symbols—use `skiprows=[1]` when loading in pandas

---

## 🚀 Quick Start Guide

### Option 1: Load Data in Python

```python
import pandas as pd
import numpy as np

# Load emerging markets data
eem = pd.read_csv('EM_EEM_clean.csv', skiprows=[1])
eem['Date'] = pd.to_datetime(eem['Date'])
eem['Close'] = pd.to_numeric(eem['Close'], errors='coerce')

# Load our tech stocks for comparison
nvda = pd.read_csv('../data/Suggested sources/NVDA_stock_data.csv')
nvda['Date'] = pd.to_datetime(nvda['Date'], utc=True).dt.tz_localize(None)
nvda['Close'] = pd.to_numeric(nvda['Close'], errors='coerce')

# Quick correlation check
merged = pd.merge(nvda[['Date', 'Close']], eem[['Date', 'Close']],
                  on='Date', suffixes=('_nvda', '_em'))
correlation = merged['Close_nvda'].corr(merged['Close_em'])
print(f"NVDA vs EM Broad correlation: {correlation:.4f}")
```

### Option 2: Load Data in Excel/Google Sheets

1. Open any `EM_*_clean.csv` file in Excel
2. Delete Row 2 (contains ticker symbols like "EEM")
3. Date column is already formatted
4. Use Close column for price analysis

### Option 3: Use Jupyter Notebook

See example notebook template below (save as `EM_Quick_Analysis.ipynb`)

---

## 📈 Volatility Analysis Results

**Already calculated** (see `EM_Volatility_Analysis.csv`):

| Asset | Annualized Volatility (%) | Type |
|-------|--------------------------|------|
| **NVIDIA** | **53.71** | Tech Stock |
| **Apple** | **32.23** | Tech Stock |
| **Google** | **32.54** | Tech Stock |
| EM Broad (EEM) | 21.94 | EM Index |
| China (MCHI) | 31.43 | EM Index |
| India (INDA) | 23.20 | EM Index |
| Brazil (EWZ) | 36.72 | EM Index |

**Key Insight:** NVIDIA's volatility (53.7%) exceeds all EM indices, but China's 31.4% volatility approaches Apple/Google levels.

---

## 🔍 Suggested Analysis Workflows

### Workflow 1: Quick Correlation Check (30 minutes)

**Purpose:** Determine if EM indices correlate with our tech stocks

```python
import pandas as pd

# Load data
stocks = {
    'NVDA': pd.read_csv('../data/Suggested sources/NVDA_stock_data.csv'),
    'AAPL': pd.read_csv('../data/Suggested sources/AAPL_stock_data.csv'),
    'GOOGL': pd.read_csv('../data/Suggested sources/GOOGL_stock_data.csv')
}

em_indices = {
    'EM_Broad': pd.read_csv('EM_EEM_clean.csv', skiprows=[1]),
    'China': pd.read_csv('EM_MCHI_clean.csv', skiprows=[1]),
    'India': pd.read_csv('EM_INDA_clean.csv', skiprows=[1]),
    'Brazil': pd.read_csv('EM_EWZ_clean.csv', skiprows=[1])
}

# Clean dates
for name, df in {**stocks, **em_indices}.items():
    df['Date'] = pd.to_datetime(df['Date'], utc=True).dt.tz_localize(None)
    df['Close'] = pd.to_numeric(df['Close'], errors='coerce')
    df.dropna(subset=['Close'], inplace=True)

# Calculate correlations
results = []
for stock_name, stock_df in stocks.items():
    for em_name, em_df in em_indices.items():
        merged = pd.merge(stock_df[['Date', 'Close']],
                         em_df[['Date', 'Close']],
                         on='Date',
                         suffixes=('_stock', '_em'))
        if len(merged) > 30:
            corr = merged['Close_stock'].corr(merged['Close_em'])
            results.append({
                'Stock': stock_name,
                'EM_Index': em_name,
                'Correlation': round(corr, 4),
                'Data_Points': len(merged)
            })

# Display results
import pandas as pd
results_df = pd.DataFrame(results)
print(results_df.to_string(index=False))

# Save results
results_df.to_csv('EM_Correlation_Results.csv', index=False)
print("\n✓ Saved: EM_Correlation_Results.csv")
```

---

### Workflow 2: Earnings Event Analysis (60 minutes)

**Purpose:** Do earnings reactions differ during EM risk-on vs risk-off periods?

```python
import pandas as pd
import numpy as np

# Load earnings dates
earnings = pd.read_csv('../data/Suggested sources/combined_earnings_dates.csv')
earnings['date'] = pd.to_datetime(earnings['date'])

# Load stock and EM data
nvda = pd.read_csv('../data/Suggested sources/NVDA_stock_data.csv')
nvda['Date'] = pd.to_datetime(nvda['Date'], utc=True).dt.tz_localize(None)

eem = pd.read_csv('EM_EEM_clean.csv', skiprows=[1])
eem['Date'] = pd.to_datetime(eem['Date'])
eem['Close'] = pd.to_numeric(eem['Close'], errors='coerce')

# Define EM regime (simple momentum-based)
eem['EM_return_30d'] = eem['Close'].pct_change(30)
eem['EM_regime'] = np.where(eem['EM_return_30d'] > 0.02, 'Risk-On',
                   np.where(eem['EM_return_30d'] < -0.02, 'Risk-Off', 'Neutral'))

# Merge with earnings dates
nvda_earnings = earnings[earnings['ticker'] == 'NVDA'].copy()

for idx, row in nvda_earnings.iterrows():
    earn_date = row['date']

    # Get EM regime on earnings date
    em_regime = eem[eem['Date'] == earn_date]['EM_regime'].values
    if len(em_regime) > 0:
        nvda_earnings.loc[idx, 'EM_Regime'] = em_regime[0]

    # Calculate post-earnings drift (5-day return)
    stock_price_t0 = nvda[nvda['Date'] == earn_date]['Close'].values
    stock_price_t5 = nvda[nvda['Date'] == earn_date + pd.Timedelta(days=5)]['Close'].values

    if len(stock_price_t0) > 0 and len(stock_price_t5) > 0:
        drift = (stock_price_t5[0] - stock_price_t0[0]) / stock_price_t0[0]
        nvda_earnings.loc[idx, 'Post_Earnings_Drift_5d'] = drift

# Analyze drift by regime
print("\nPost-Earnings Drift by EM Regime:")
print(nvda_earnings.groupby('EM_Regime')['Post_Earnings_Drift_5d'].agg(['mean', 'std', 'count']))

# Save results
nvda_earnings.to_csv('NVDA_Earnings_EM_Regime_Analysis.csv', index=False)
print("\n✓ Saved: NVDA_Earnings_EM_Regime_Analysis.csv")
```

---

### Workflow 3: Visualisation Examples (30 minutes)

**Purpose:** Create charts showing EM context

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Load data
nvda = pd.read_csv('../data/Suggested sources/NVDA_stock_data.csv')
nvda['Date'] = pd.to_datetime(nvda['Date'], utc=True).dt.tz_localize(None)
nvda['Close'] = pd.to_numeric(nvda['Close'], errors='coerce')

eem = pd.read_csv('EM_EEM_clean.csv', skiprows=[1])
eem['Date'] = pd.to_datetime(eem['Date'])
eem['Close'] = pd.to_numeric(eem['Close'], errors='coerce')

# Normalize prices to 100 (for comparison)
nvda['Normalized'] = (nvda['Close'] / nvda['Close'].iloc[0]) * 100
eem['Normalized'] = (eem['Close'] / eem['Close'].iloc[0]) * 100

# Plot
fig, ax = plt.subplots(2, 1, figsize=(14, 10))

# Chart 1: Price evolution
ax[0].plot(nvda['Date'], nvda['Normalized'], label='NVIDIA', linewidth=2, color='#76B900')
ax[0].plot(eem['Date'], eem['Normalized'], label='EM Broad (EEM)', linewidth=2, color='#FF6B35')
ax[0].set_title('NVIDIA vs Emerging Markets (2020-2025) - Normalized to 100', fontsize=14, fontweight='bold')
ax[0].set_ylabel('Normalized Price (Base=100)', fontsize=12)
ax[0].legend(fontsize=11)
ax[0].grid(alpha=0.3)

# Chart 2: Rolling correlation
merged = pd.merge(nvda[['Date', 'Close']], eem[['Date', 'Close']], on='Date', suffixes=('_nvda', '_em'))
merged['Rolling_Corr_90d'] = merged['Close_nvda'].rolling(90).corr(merged['Close_em'])

ax[1].plot(merged['Date'], merged['Rolling_Corr_90d'], linewidth=2, color='#1E88E5')
ax[1].axhline(y=0, color='red', linestyle='--', alpha=0.5)
ax[1].set_title('90-Day Rolling Correlation: NVIDIA vs EM', fontsize=14, fontweight='bold')
ax[1].set_xlabel('Date', fontsize=12)
ax[1].set_ylabel('Correlation Coefficient', fontsize=12)
ax[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig('NVDA_vs_EM_Analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: NVDA_vs_EM_Analysis.png")
plt.show()
```

---

## 🧪 Data Quality Notes

### Known Issues:

1. **Date Format Inconsistency:**
   - Tech stock CSVs have timezone info (UTC-05:00)
   - EM CSVs are timezone-naive
   - **Solution:** Use `.dt.tz_localize(None)` to strip timezones before merging

2. **Header Row in Clean Files:**
   - Row 2 contains ticker symbols (e.g., "EEM", "MCHI")
   - **Solution:** Use `skiprows=[1]` when loading

3. **Missing Data:**
   - Different markets have different trading holidays
   - EM indices may have fewer observations than US stocks
   - **Solution:** Use `join='inner'` when merging to keep only overlapping dates

4. **Data Type Issues:**
   - Some Close prices loaded as strings
   - **Solution:** Use `pd.to_numeric(df['Close'], errors='coerce')`

### Data Validation Checklist:

```python
# Quick validation script
import pandas as pd

files = [
    'EM_EEM_clean.csv',
    'EM_MCHI_clean.csv',
    'EM_INDA_clean.csv',
    'EM_EWZ_clean.csv'
]

print("Data Validation Report")
print("=" * 60)

for file in files:
    df = pd.read_csv(file, skiprows=[1])
    df['Date'] = pd.to_datetime(df['Date'])
    df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

    print(f"\n{file}:")
    print(f"  Records: {len(df)}")
    print(f"  Date Range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"  Missing Close prices: {df['Close'].isna().sum()}")
    print(f"  Mean Close: ${df['Close'].mean():.2f}")
    print(f"  Std Dev: ${df['Close'].std():.2f}")
```

---

## 📚 Reference Information

### What Are These ETFs?

**EEM (iShares MSCI Emerging Markets ETF):**
- Broad emerging markets exposure
- Top holdings: China (~24%), India (~20%), Taiwan, Korea
- Largest EM ETF by assets ($18B+ AUM)

**MCHI (iShares MSCI China ETF):**
- China-specific exposure
- Tracks Chinese companies across all sectors
- Useful for isolating China impact on tech stocks

**INDA (iShares MSCI India ETF):**
- India-specific exposure
- Fastest-growing major EM economy (Morgan Stanley, 2024)
- Important for NVIDIA data center growth, Google cloud expansion

**EWZ (iShares MSCI Brazil ETF):**
- Brazil-specific exposure
- High volatility (36.7% annualized)
- Commodity-driven economy

### Why These Indices Matter for Our Project:

1. **Revenue Exposure:** NVIDIA, Apple, Google derive significant revenue from EM
2. **Supply Chain:** Apple manufacturing concentrated in China
3. **Macro Context:** EM economic health affects tech product demand
4. **Risk Management:** EM crises may amplify tech stock drawdowns
5. **Sentiment:** EM selloffs create risk-off positioning affecting all equities

---

## 🔄 Reproducing This Data Collection

### Prerequisites:
```bash
pip install yfinance pandas numpy
```

### Run the Collection Script:
```bash
cd "Emerging markets"
python collect_em_data.py
```

The script will:
1. Download 5 EM ETFs from Yahoo Finance (2020-2025)
2. Save as clean CSV files
3. Calculate volatility analysis
4. Generate summary report

**Time to run:** ~2-3 minutes

---

## 💡 Analysis Ideas for Team

### Quick Wins (15-30 min each):

1. **Correlation Heatmap:**
   - Create correlation matrix of all 3 stocks × 4 EM indices
   - Identify strongest/weakest relationships

2. **Volatility Comparison Chart:**
   - Bar chart: Tech stocks vs EM indices volatility
   - Highlight NVIDIA's exceptional 53.7% vol

3. **Earnings Period Analysis:**
   - Filter EM data to ±10 days around our earnings dates
   - Check if EM movements predict earnings reactions

### Deep Dives (1-2 hours each):

4. **Regime-Based Backtesting:**
   - Split our signal backtests by EM risk-on vs risk-off
   - Compare Sharpe ratios across regimes

5. **China PMI Integration:**
   - Download China PMI data (FRED)
   - Test if PMI predicts Apple earnings surprises (supply chain proxy)

6. **Currency Effects:**
   - Analyze CNY/USD, INR/USD movements
   - Correlation with tech stock earnings reactions

---

## 📞 Questions or Issues?

**Contact:** George (Resource Investigator)

**Common Questions:**

**Q: Which EM index should I use?**
A: Start with `EM_EEM_clean.csv` (broad EM). If you find strong correlation, drill down to China/India/Brazil.

**Q: How do I handle date mismatches when merging?**
A: Use `pd.merge(..., on='Date', how='inner')` to keep only overlapping dates.

**Q: The correlations are empty/NaN?**
A: Check date formats match. Use `.dt.tz_localize(None)` on timezone-aware dates.

**Q: Should we definitely include this in Assignment 2?**
A: See `EM_Integration_Proposal.md` for team discussion. Recommendation: Light touch for A2, deep dive for A3.

**Q: How do I re-run the data collection?**
A: Run `python collect_em_data.py` - takes 2-3 minutes.

---

## ✅ Next Steps

1. **Read:** `EM_Integration_Proposal.md` for context and recommendation
2. **Run:** Quick correlation check (Workflow 1 above) - 30 minutes
3. **Decide:** Team meeting discussion - include in A2 or not?
4. **Optional:** Explore deeper analysis workflows if interested

---

**Data collected:** 21 October 2025
**Last updated:** 23 October 2025
**Status:** Ready for team use

**All data and analysis available in this folder. Let's discuss at our next team meeting!** 🚀
