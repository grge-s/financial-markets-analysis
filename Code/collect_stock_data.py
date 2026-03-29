"""
Stock Price Data Collection Script
Collects historical stock price data for NVIDIA, Apple, and Google
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
import os

# Configuration
TICKERS = ['NVDA', 'AAPL', 'GOOGL']
COMPANY_NAMES = {
    'NVDA': 'NVIDIA',
    'AAPL': 'Apple',
    'GOOGL': 'Google'
}
START_DATE = '2020-01-01'
END_DATE = datetime.today().strftime('%Y-%m-%d')
DATA_DIR = 'data'

def create_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

def download_stock_data(ticker):
    """Download historical stock data for a given ticker"""
    print(f"\nDownloading data for {COMPANY_NAMES[ticker]} ({ticker})...")

    try:
        # Download data from Yahoo Finance
        stock = yf.Ticker(ticker)
        df = stock.history(start=START_DATE, end=END_DATE)

        # Add ticker and company name columns
        df['Ticker'] = ticker
        df['Company'] = COMPANY_NAMES[ticker]

        # Reset index to make Date a column
        df.reset_index(inplace=True)

        # Save to CSV
        filename = f"{DATA_DIR}/{ticker}_stock_data.csv"
        df.to_csv(filename, index=False)
        print(f"✓ Saved {len(df)} records to {filename}")

        return df

    except Exception as e:
        print(f"✗ Error downloading {ticker}: {str(e)}")
        return None

def create_combined_dataset(dataframes):
    """Combine all stock data into one dataset"""
    if not dataframes:
        print("No data to combine")
        return

    combined = pd.concat(dataframes, ignore_index=True)
    filename = f"{DATA_DIR}/combined_stock_data.csv"
    combined.to_csv(filename, index=False)
    print(f"\n✓ Combined dataset saved to {filename}")
    print(f"Total records: {len(combined)}")
    return combined

def main():
    """Main execution function"""
    print("=" * 60)
    print("VP Analytics Project - Stock Data Collection")
    print("=" * 60)
    print(f"Date range: {START_DATE} to {END_DATE}")
    print(f"Companies: {', '.join([f'{name} ({ticker})' for ticker, name in COMPANY_NAMES.items()])}")

    # Create data directory
    create_data_directory()

    # Download data for each ticker
    dataframes = []
    for ticker in TICKERS:
        df = download_stock_data(ticker)
        if df is not None:
            dataframes.append(df)

    # Create combined dataset
    if dataframes:
        combined = create_combined_dataset(dataframes)

        # Display summary statistics
        print("\n" + "=" * 60)
        print("Data Summary")
        print("=" * 60)
        for ticker in TICKERS:
            ticker_data = combined[combined['Ticker'] == ticker]
            print(f"\n{COMPANY_NAMES[ticker]} ({ticker}):")
            print(f"  Records: {len(ticker_data)}")
            print(f"  Date range: {ticker_data['Date'].min()} to {ticker_data['Date'].max()}")
            print(f"  Price range: ${ticker_data['Close'].min():.2f} - ${ticker_data['Close'].max():.2f}")

    print("\n" + "=" * 60)
    print("Data collection complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
