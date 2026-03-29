"""
Emerging Markets Data Collection Script
VP Analytics Employer Project

Purpose: Collect emerging markets ETF data for hedge fund strategy analysis
Author: George
Date: 21 October 2025

This script downloads historical data for major emerging markets ETFs
to analyze their impact on NVIDIA, Apple, and Google earnings strategies.
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime
import os

# Configuration
START_DATE = '2020-01-01'
END_DATE = '2025-10-21'
OUTPUT_DIR = '.'  # Current directory

# Emerging Markets ETFs to collect
EM_TICKERS = {
    'EEM': 'iShares MSCI Emerging Markets ETF',
    'VWO': 'Vanguard FTSE Emerging Markets ETF',
    'MCHI': 'iShares MSCI China ETF',
    'INDA': 'iShares MSCI India ETF',
    'EWZ': 'iShares MSCI Brazil ETF'
}

# Additional indices (optional)
ADDITIONAL_INDICES = {
    '000001.SS': 'Shanghai Composite Index',
    '^BVSP': 'Bovespa Brazil Index',
    '^NSEI': 'NIFTY 50 India Index'
}


def download_em_data(ticker, name, start_date, end_date):
    """
    Download emerging markets data from Yahoo Finance

    Args:
        ticker (str): Yahoo Finance ticker symbol
        name (str): Human-readable name of the index
        start_date (str): Start date in 'YYYY-MM-DD' format
        end_date (str): End date in 'YYYY-MM-DD' format

    Returns:
        pd.DataFrame: Downloaded data with Date, OHLCV columns
    """
    try:
        print(f"Downloading {ticker}: {name}...")
        data = yf.download(ticker, start=start_date, end=end_date, progress=False)

        if data.empty:
            print(f"  ✗ No data available for {ticker}")
            return None

        # Reset index to have Date as column
        data = data.reset_index()

        print(f"  ✓ Downloaded {len(data)} records")
        return data

    except Exception as e:
        print(f"  ✗ Error downloading {ticker}: {str(e)}")
        return None


def save_clean_csv(data, ticker, output_dir):
    """
    Save data to CSV with clean formatting

    Args:
        data (pd.DataFrame): Data to save
        ticker (str): Ticker symbol for filename
        output_dir (str): Directory to save file

    Returns:
        str: Filename of saved file
    """
    # Clean ticker for filename (remove special characters)
    clean_ticker = ticker.replace('^', '').replace('.', '_')
    filename = os.path.join(output_dir, f"EM_{clean_ticker}_clean.csv")

    # Save to CSV
    data.to_csv(filename, index=False)

    return filename


def calculate_volatility(data, ticker, name):
    """
    Calculate annualized volatility from price data

    Args:
        data (pd.DataFrame): Price data with 'Close' column
        ticker (str): Ticker symbol
        name (str): Human-readable name

    Returns:
        dict: Volatility statistics
    """
    try:
        # Calculate daily returns
        data_sorted = data.sort_values('Date').copy()
        data_sorted['Close'] = pd.to_numeric(data_sorted['Close'], errors='coerce')
        returns = data_sorted['Close'].pct_change().dropna()

        # Annualized volatility (252 trading days)
        ann_vol = returns.std() * np.sqrt(252) * 100

        return {
            'Asset': name,
            'Ticker': ticker,
            'Volatility_%': round(ann_vol, 2),
            'Type': 'EM Index'
        }

    except Exception as e:
        print(f"  ✗ Error calculating volatility for {ticker}: {str(e)}")
        return None


def main():
    """
    Main execution function
    """
    print("=" * 70)
    print("EMERGING MARKETS DATA COLLECTION")
    print("VP Analytics Employer Project")
    print("=" * 70)
    print(f"\nDate Range: {START_DATE} to {END_DATE}")
    print(f"Output Directory: {OUTPUT_DIR}\n")

    # Storage for all data
    all_data = {}
    volatility_results = []

    # Download main EM ETFs
    print("\n" + "=" * 70)
    print("STEP 1: Downloading EM ETFs")
    print("=" * 70)

    for ticker, name in EM_TICKERS.items():
        data = download_em_data(ticker, name, START_DATE, END_DATE)

        if data is not None:
            # Save to CSV
            filename = save_clean_csv(data, ticker, OUTPUT_DIR)
            print(f"  ✓ Saved: {filename}")

            # Store for analysis
            all_data[ticker] = data

            # Calculate volatility
            vol_stats = calculate_volatility(data, ticker, name)
            if vol_stats:
                volatility_results.append(vol_stats)

    # Download additional indices (optional)
    print("\n" + "=" * 70)
    print("STEP 2: Downloading Additional Indices (Optional)")
    print("=" * 70)

    for ticker, name in ADDITIONAL_INDICES.items():
        data = download_em_data(ticker, name, START_DATE, END_DATE)

        if data is not None:
            # Clean ticker for filename
            clean_ticker = ticker.replace('^', '').replace('.', '_')
            filename = os.path.join(OUTPUT_DIR, f"EM_{clean_ticker}_2020_2025.csv")
            data.to_csv(filename, index=False)
            print(f"  ✓ Saved: {filename}")

    # Calculate and save volatility analysis
    print("\n" + "=" * 70)
    print("STEP 3: Volatility Analysis")
    print("=" * 70)

    if volatility_results:
        vol_df = pd.DataFrame(volatility_results)
        vol_filename = os.path.join(OUTPUT_DIR, 'EM_Volatility_Analysis.csv')
        vol_df.to_csv(vol_filename, index=False)

        print("\nVolatility Results:")
        print(vol_df.to_string(index=False))
        print(f"\n✓ Saved: {vol_filename}")

    # Summary report
    print("\n" + "=" * 70)
    print("SUMMARY REPORT")
    print("=" * 70)

    print(f"\n✓ Successfully collected {len(all_data)} EM ETF datasets")
    print(f"✓ Date range: {START_DATE} to {END_DATE}")
    print(f"✓ Average records per ETF: {sum(len(df) for df in all_data.values()) // len(all_data) if all_data else 0}")

    print("\n📁 Files Created:")
    for ticker in EM_TICKERS.keys():
        clean_ticker = ticker.replace('^', '').replace('.', '_')
        print(f"   • EM_{clean_ticker}_clean.csv")

    print(f"   • EM_Volatility_Analysis.csv")

    print("\n" + "=" * 70)
    print("✅ DATA COLLECTION COMPLETE")
    print("=" * 70)

    print("\nNext Steps:")
    print("1. Review EM_Volatility_Analysis.csv for risk comparison")
    print("2. Use EM_*_clean.csv files for correlation analysis")
    print("3. See README.md for analysis workflows")
    print("4. Discuss integration approach with team (see EM_Integration_Proposal.md)")

    return all_data, volatility_results


def compare_with_tech_stocks(em_data_dict):
    """
    Optional: Compare EM data with tech stocks if available

    Args:
        em_data_dict (dict): Dictionary of EM dataframes

    Returns:
        pd.DataFrame: Correlation results
    """
    try:
        print("\n" + "=" * 70)
        print("BONUS: Tech Stock Comparison (if data available)")
        print("=" * 70)

        # Try to load tech stock data
        tech_stocks_path = '../data/Suggested sources/'
        tech_files = {
            'NVDA': f'{tech_stocks_path}NVDA_stock_data.csv',
            'AAPL': f'{tech_stocks_path}AAPL_stock_data.csv',
            'GOOGL': f'{tech_stocks_path}GOOGL_stock_data.csv'
        }

        tech_data = {}
        for stock, filepath in tech_files.items():
            if os.path.exists(filepath):
                df = pd.read_csv(filepath)
                df['Date'] = pd.to_datetime(df['Date'], utc=True).dt.tz_localize(None)
                df['Close'] = pd.to_numeric(df['Close'], errors='coerce')
                tech_data[stock] = df
                print(f"  ✓ Loaded {stock} data ({len(df)} records)")

        if not tech_data:
            print("  ℹ Tech stock data not found - skipping comparison")
            return None

        # Calculate correlations
        correlation_results = []

        for stock_name, stock_df in tech_data.items():
            for ticker, em_df in em_data_dict.items():
                # Prepare EM data
                em_df_clean = em_df.copy()
                em_df_clean['Date'] = pd.to_datetime(em_df_clean['Date'])
                em_df_clean['Close'] = pd.to_numeric(em_df_clean['Close'], errors='coerce')

                # Merge on date
                merged = pd.merge(
                    stock_df[['Date', 'Close']],
                    em_df_clean[['Date', 'Close']],
                    on='Date',
                    suffixes=('_stock', '_em')
                )
                merged = merged.dropna()

                if len(merged) > 30:
                    corr = merged['Close_stock'].corr(merged['Close_em'])
                    correlation_results.append({
                        'Stock': stock_name,
                        'EM_Index': EM_TICKERS.get(ticker, ticker),
                        'Correlation': round(corr, 4),
                        'Data_Points': len(merged)
                    })

        if correlation_results:
            corr_df = pd.DataFrame(correlation_results)
            corr_filename = os.path.join(OUTPUT_DIR, 'EM_Stock_Correlations.csv')
            corr_df.to_csv(corr_filename, index=False)

            print("\nCorrelation Results:")
            print(corr_df.to_string(index=False))
            print(f"\n✓ Saved: {corr_filename}")

            return corr_df

    except Exception as e:
        print(f"  ℹ Could not complete tech stock comparison: {str(e)}")
        return None


if __name__ == "__main__":
    """
    Execute data collection when script is run directly
    """
    # Run main collection
    em_data, volatility = main()

    # Optional: Compare with tech stocks
    if em_data:
        try:
            compare_with_tech_stocks(em_data)
        except:
            pass  # Silently skip if tech data not available

    print("\n🎉 All done! Check the files in this directory.\n")
