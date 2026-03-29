
"""
Create Master Merged Datasets
Generates three formats: Wide, Long, and Separate Files
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime

def load_data():
    """Load all data files"""
    print("="*70)
    print("Loading Data Files")
    print("="*70)

    data_dir = Path("Data_Separate_Files")

    # Load stock prices
    print("\nLoading stock prices...")
    stocks = pd.read_csv(data_dir / "Stock_Prices_2020_2025.csv")
    stocks['Date'] = pd.to_datetime(stocks['Date'])
    print(f"  ✓ {len(stocks)} daily stock records")

    # Load earnings
    print("\n Loading earnings...")
    earnings = pd.read_csv(data_dir / "Earnings_2020_2025.csv")
    earnings['Earnings_Date'] = pd.to_datetime(earnings['Earnings_Date'])
    earnings = earnings.rename(columns={'Earnings_Date': 'Date'})
    print(f"  ✓ {len(earnings)} earnings events")

    # Load quarterly financials
    print("\n Loading quarterly financials...")
    financials = pd.read_csv(data_dir / "Quarterly_Financials_2020_2025.csv")
    financials['Date'] = pd.to_datetime(financials['Date'])
    print(f"  ✓ {len(financials)} quarterly financial records")

    # Load macro data
    print("\n Loading macro indicators...")
    fed_funds = pd.read_csv(data_dir / "Fed_Funds_Rate_2020_2025.csv")
    fed_funds['Date'] = pd.to_datetime(fed_funds['Date'])
    print(f"  ✓ Fed Funds Rate: {len(fed_funds)} records")

    cpi = pd.read_csv(data_dir / "CPI_2020_2025.csv")
    cpi['Date'] = pd.to_datetime(cpi['Date'])
    print(f"  ✓ CPI: {len(cpi)} records")

    pce = pd.read_csv(data_dir / "PCE_2020_2025.csv")
    pce['Date'] = pd.to_datetime(pce['Date'])
    print(f"  ✓ PCE: {len(pce)} records")

    core_pce = pd.read_csv(data_dir / "Core_PCE_2020_2025.csv")
    core_pce['Date'] = pd.to_datetime(core_pce['Date'])
    print(f"  ✓ Core PCE: {len(core_pce)} records")

    yield_curve = pd.read_csv(data_dir / "Yield_Curve_2020_2025.csv")
    yield_curve['Date'] = pd.to_datetime(yield_curve['Date'])
    print(f"  ✓ Yield Curve: {len(yield_curve)} records")

    unemployment = pd.read_csv(data_dir / "Unemployment_Rate_2020_2025.csv")
    unemployment['Date'] = pd.to_datetime(unemployment['Date'])
    print(f"  ✓ Unemployment: {len(unemployment)} records")

    fed_balance = pd.read_csv(data_dir / "Fed_Balance_Sheet_2020_2025.csv")
    fed_balance['Date'] = pd.to_datetime(fed_balance['Date'])
    print(f"  ✓ Fed Balance Sheet: {len(fed_balance)} records")

    # Load events
    print("\n Loading Fed events...")
    qe_qt = pd.read_csv(data_dir / "QE_QT_Events_2020_2025.csv")
    qe_qt['Start_Date'] = pd.to_datetime(qe_qt['Start_Date'])
    print(f"  ✓ QE/QT Events: {len(qe_qt)} events")

    fomc = pd.read_csv(data_dir / "FOMC_Meetings_2020_2025.csv")
    fomc['Date'] = pd.to_datetime(fomc['Date'])
    print(f"  ✓ FOMC Meetings: {len(fomc)} meetings")

    return {
        'stocks': stocks,
        'earnings': earnings,
        'financials': financials,
        'fed_funds': fed_funds,
        'cpi': cpi,
        'pce': pce,
        'core_pce': core_pce,
        'yield_curve': yield_curve,
        'unemployment': unemployment,
        'fed_balance': fed_balance,
        'qe_qt': qe_qt,
        'fomc': fomc
    }


def create_long_format(data):
    """Create long format: Multiple rows per date (one per stock)"""
    print("\n" + "="*70)
    print("Creating LONG FORMAT Dataset")
    print("="*70)

    stocks = data['stocks'].copy()
    earnings = data['earnings'].copy()
    financials = data['financials'].copy()

    # Normalize dates (remove time component for matching)
    stocks['Date_normalized'] = pd.to_datetime(stocks['Date']).dt.normalize()
    earnings['Date_normalized'] = pd.to_datetime(earnings['Date']).dt.normalize()
    financials['Date_normalized'] = pd.to_datetime(financials['Date']).dt.normalize()

    # Merge stocks with earnings (left join - keep all stock days)
    print("\n1. Merging stocks with earnings...")
    merged = stocks.merge(
        earnings[['Date_normalized', 'Ticker', 'EPS_Estimate', 'Reported_EPS', 'Surprise_Pct']],
        on=['Date_normalized', 'Ticker'],
        how='left'
    )
    # Drop the normalized date column, keep original Date
    merged = merged.drop('Date_normalized', axis=1)
    print(f"   ✓ {len(merged)} records")

    # Merge with financials (left join)
    print("2. Merging with quarterly financials...")
    # Add Date_normalized back for financials merge
    merged['Date_normalized'] = pd.to_datetime(merged['Date']).dt.normalize()
    merged = merged.merge(
        financials[['Date_normalized', 'Ticker', 'Total_Revenue', 'Gross_Profit',
                   'Operating_Income', 'Net_Income', 'EBITDA']],
        on=['Date_normalized', 'Ticker'],
        how='left'
    )
    # Drop normalized date again
    merged = merged.drop('Date_normalized', axis=1)
    print(f"   ✓ {len(merged)} records")

    # Merge macro data (forward fill for daily frequency)
    print("3. Merging macro indicators...")

    # Get all unique dates
    all_dates = pd.DataFrame({'Date': sorted(merged['Date'].unique())})

    # Merge each macro indicator with forward fill
    macro_merged = all_dates.copy()

    for name, df, col in [
        ('Fed_Funds_Rate', data['fed_funds'], 'FEDFUNDS'),
        ('CPI', data['cpi'], 'CPIAUCSL'),
        ('PCE', data['pce'], 'PCEPI'),
        ('Core_PCE', data['core_pce'], 'PCEPILFE'),
        ('Yield_Curve', data['yield_curve'], 'T10Y2Y'),
        ('Unemployment', data['unemployment'], 'UNRATE'),
        ('Fed_Balance_Sheet', data['fed_balance'], 'WALCL')
    ]:
        macro_merged = macro_merged.merge(df, on='Date', how='left')
        macro_merged = macro_merged.rename(columns={col: name})
        macro_merged[name] = macro_merged[name].ffill()

    # Merge macro with main dataset
    merged = merged.merge(macro_merged, on='Date', how='left')
    print(f"   ✓ {len(merged)} records with macro data")

    # Sort by Ticker and Date
    merged = merged.sort_values(['Ticker', 'Date']).reset_index(drop=True)

    # Save
    output_file = 'Data_Long_Format/Master_Dataset_Long_Format.csv'
    merged.to_csv(output_file, index=False)

    print(f"\n Long format saved: {output_file}")
    print(f"   Shape: {merged.shape[0]} rows × {merged.shape[1]} columns")
    print(f"   Date range: {merged['Date'].min()} to {merged['Date'].max()}")

    return merged


def create_wide_format(data):
    """Create wide format: One row per date with all stocks as columns"""
    print("\n" + "="*70)
    print("Creating WIDE FORMAT Dataset")
    print("="*70)

    stocks = data['stocks'].copy()

    # Get all unique dates
    all_dates = pd.DataFrame({'Date': sorted(stocks['Date'].unique())})

    print("\n1. Pivoting stock prices...")
    # Pivot stock data - one column per ticker for each metric
    stock_metrics = ['Open', 'High', 'Low', 'Close', 'Volume', 'Adj Close']

    wide_df = all_dates.copy()

    for ticker in ['AAPL', 'GOOGL', 'NVDA']:
        ticker_data = stocks[stocks['Ticker'] == ticker][['Date'] + stock_metrics].copy()
        ticker_data = ticker_data.rename(columns={
            col: f'{ticker}_{col}' for col in stock_metrics
        })
        wide_df = wide_df.merge(ticker_data, on='Date', how='left')

    print(f"   ✓ {len(wide_df)} records")

    # Add macro data
    print("2. Adding macro indicators...")
    for name, df, col in [
        ('Fed_Funds_Rate', data['fed_funds'], 'FEDFUNDS'),
        ('CPI', data['cpi'], 'CPIAUCSL'),
        ('PCE', data['pce'], 'PCEPI'),
        ('Core_PCE', data['core_pce'], 'PCEPILFE'),
        ('Yield_Curve', data['yield_curve'], 'T10Y2Y'),
        ('Unemployment', data['unemployment'], 'UNRATE'),
        ('Fed_Balance_Sheet', data['fed_balance'], 'WALCL')
    ]:
        wide_df = wide_df.merge(df, on='Date', how='left')
        wide_df = wide_df.rename(columns={col: name})
        wide_df[name] = wide_df[name].ffill()

    print(f"   ✓ {len(wide_df)} records with macro data")

    # Sort by date
    wide_df = wide_df.sort_values('Date').reset_index(drop=True)

    # Save
    output_file = 'Data_Wide_Format/Master_Dataset_Wide_Format.csv'
    wide_df.to_csv(output_file, index=False)

    print(f"\n Wide format saved: {output_file}")
    print(f"   Shape: {wide_df.shape[0]} rows × {wide_df.shape[1]} columns")
    print(f"   Date range: {wide_df['Date'].min()} to {wide_df['Date'].max()}")

    return wide_df


def create_summary_stats(long_df, wide_df):
    """Create summary statistics file"""
    print("\n" + "="*70)
    print("Creating Summary Statistics")
    print("="*70)

    summary = []

    # Dataset info
    summary.append("# Master Analysis Dataset Summary\n")
    summary.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    summary.append(f"Date Range: 2020-01-01 to 2025-12-31\n\n")

    # Long format summary
    summary.append("## Long Format Dataset\n")
    summary.append(f"- File: Data_Long_Format/Master_Dataset_Long_Format.csv\n")
    summary.append(f"- Shape: {long_df.shape[0]:,} rows × {long_df.shape[1]} columns\n")
    summary.append(f"- Stocks: {long_df['Ticker'].nunique()} (AAPL, GOOGL, NVDA)\n")
    summary.append(f"- Daily records per stock: {long_df.groupby('Ticker').size().mean():.0f} avg\n")
    summary.append(f"- Earnings events: {long_df['Reported_EPS'].notna().sum()}\n")
    summary.append(f"- Quarterly financials: {long_df['Total_Revenue'].notna().sum()}\n\n")

    # Wide format summary
    summary.append("## Wide Format Dataset\n")
    summary.append(f"- File: Data_Wide_Format/Master_Dataset_Wide_Format.csv\n")
    summary.append(f"- Shape: {wide_df.shape[0]:,} rows × {wide_df.shape[1]} columns\n")
    summary.append(f"- One row per trading day\n")
    summary.append(f"- All 3 stocks as separate columns\n\n")

    # Separate files summary
    summary.append("## Separate Files (Data_Separate_Files/)\n")
    summary.append("- Stock_Prices_2020_2025.csv\n")
    summary.append("- Earnings_2020_2025.csv\n")
    summary.append("- Quarterly_Financials_2020_2025.csv\n")
    summary.append("- Fed_Funds_Rate_2020_2025.csv\n")
    summary.append("- CPI_2020_2025.csv\n")
    summary.append("- PCE_2020_2025.csv\n")
    summary.append("- Core_PCE_2020_2025.csv\n")
    summary.append("- Yield_Curve_2020_2025.csv\n")
    summary.append("- Unemployment_Rate_2020_2025.csv\n")
    summary.append("- Fed_Balance_Sheet_2020_2025.csv\n")
    summary.append("- QE_QT_Events_2020_2025.csv\n")
    summary.append("- FOMC_Meetings_2020_2025.csv\n\n")

    # Save summary
    with open('DATASET_SUMMARY.txt', 'w') as f:
        f.writelines(summary)

    print(" Summary saved: DATASET_SUMMARY.txt")


def main():
    """Main function"""
    print("\n" + "="*70)
    print("MASTER DATASET CREATOR")
    print("Creating 3 formats: Wide, Long, Separate Files")
    print("="*70)

    # Load all data
    data = load_data()

    # Create long format
    long_df = create_long_format(data)

    # Create wide format
    wide_df = create_wide_format(data)

    # Create summary
    create_summary_stats(long_df, wide_df)

    print("\n" + "="*70)
    print(" ALL DATASETS CREATED SUCCESSFULLY!")
    print("="*70)
    print("\nFiles created:")
    print("  1. Data_Long_Format/Master_Dataset_Long_Format.csv")
    print("  2. Data_Wide_Format/Master_Dataset_Wide_Format.csv")
    print("  3. Data_Separate_Files/ (12 individual CSV files)")
    print("  4. DATASET_SUMMARY.txt")
    print("\n")


if __name__ == "__main__":
    main()
