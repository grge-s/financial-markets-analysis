"""
Earnings Data Collection Script
Collects earnings dates and financial metrics for NVIDIA, Apple, and Google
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
DATA_DIR = 'data'

def create_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

def get_earnings_dates(ticker):
    """Get earnings dates for a ticker"""
    print(f"\nFetching earnings dates for {COMPANY_NAMES[ticker]} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)

        # Get earnings dates
        earnings_dates = stock.earnings_dates

        if earnings_dates is not None and not earnings_dates.empty:
            # Reset index to make date a column
            earnings_df = earnings_dates.reset_index()
            earnings_df.columns = ['Earnings_Date', 'EPS_Estimate', 'Reported_EPS', 'Surprise_Pct']

            # Add ticker and company info
            earnings_df['Ticker'] = ticker
            earnings_df['Company'] = COMPANY_NAMES[ticker]

            # Reorder columns
            earnings_df = earnings_df[['Ticker', 'Company', 'Earnings_Date',
                                       'EPS_Estimate', 'Reported_EPS', 'Surprise_Pct']]

            # Save to CSV
            filename = f"{DATA_DIR}/{ticker}_earnings_dates.csv"
            earnings_df.to_csv(filename, index=False)
            print(f"✓ Saved {len(earnings_df)} earnings dates to {filename}")

            return earnings_df
        else:
            print(f"⚠ No earnings data available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching earnings data for {ticker}: {str(e)}")
        return None

def get_financial_metrics(ticker):
    """Get key financial metrics from quarterly financials"""
    print(f"\nFetching financial metrics for {COMPANY_NAMES[ticker]} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)

        # Get quarterly financials
        financials = stock.quarterly_financials

        if financials is not None and not financials.empty:
            # Transpose so dates are rows
            fin_df = financials.T
            fin_df.reset_index(inplace=True)
            fin_df.rename(columns={'index': 'Date'}, inplace=True)

            # Select key metrics (if available)
            key_metrics = ['Total Revenue', 'Gross Profit', 'Operating Income',
                          'Net Income', 'EBITDA']

            available_metrics = [col for col in key_metrics if col in fin_df.columns]

            if available_metrics:
                fin_df = fin_df[['Date'] + available_metrics]
                fin_df['Ticker'] = ticker
                fin_df['Company'] = COMPANY_NAMES[ticker]

                # Save to CSV
                filename = f"{DATA_DIR}/{ticker}_financial_metrics.csv"
                fin_df.to_csv(filename, index=False)
                print(f"✓ Saved financial metrics to {filename}")
                print(f"  Metrics: {', '.join(available_metrics)}")

                return fin_df
            else:
                print(f"⚠ No standard financial metrics found for {ticker}")
                return None
        else:
            print(f"⚠ No financial data available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching financial metrics for {ticker}: {str(e)}")
        return None

def create_combined_earnings_dataset(earnings_dfs):
    """Combine all earnings data into one dataset"""
    if not earnings_dfs:
        print("No earnings data to combine")
        return None

    combined = pd.concat(earnings_dfs, ignore_index=True)
    combined = combined.sort_values(['Ticker', 'Earnings_Date'])

    filename = f"{DATA_DIR}/combined_earnings_data.csv"
    combined.to_csv(filename, index=False)
    print(f"\n✓ Combined earnings dataset saved to {filename}")
    print(f"Total earnings events: {len(combined)}")

    return combined

def main():
    """Main execution function"""
    print("=" * 60)
    print("VP Analytics Project - Earnings Data Collection")
    print("=" * 60)
    print(f"Companies: {', '.join([f'{name} ({ticker})' for ticker, name in COMPANY_NAMES.items()])}")
    print("\nNote: This script uses yfinance to collect earnings data.")
    print("Data availability may vary by company and time period.")

    # Create data directory
    create_data_directory()

    earnings_dataframes = []

    # Collect data for each ticker
    for ticker in TICKERS:
        print("\n" + "-" * 60)

        # Get earnings dates
        earnings_df = get_earnings_dates(ticker)
        if earnings_df is not None:
            earnings_dataframes.append(earnings_df)

        # Get financial metrics
        financial_df = get_financial_metrics(ticker)

    # Create combined earnings dataset
    if earnings_dataframes:
        combined = create_combined_earnings_dataset(earnings_dataframes)

        # Display summary
        print("\n" + "=" * 60)
        print("Earnings Data Summary")
        print("=" * 60)
        for ticker in TICKERS:
            ticker_earnings = combined[combined['Ticker'] == ticker]
            print(f"\n{COMPANY_NAMES[ticker]} ({ticker}):")
            print(f"  Total earnings events: {len(ticker_earnings)}")
            if not ticker_earnings.empty:
                print(f"  Date range: {ticker_earnings['Earnings_Date'].min()} to {ticker_earnings['Earnings_Date'].max()}")
                print(f"  Events with EPS data: {ticker_earnings['Reported_EPS'].notna().sum()}")

    print("\n" + "=" * 60)
    print("Earnings data collection complete!")
    print("=" * 60)
    print("\nNote: You may want to supplement this data with:")
    print("  • Manual collection from company investor relations sites")
    print("  • SEC EDGAR filings (10-Q, 10-K reports)")
    print("  • Financial news APIs for earnings announcements")

if __name__ == "__main__":
    main()
