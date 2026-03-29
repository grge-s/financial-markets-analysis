"""
Additional Data Collection Script
Collects supplementary datasets for enhanced analysis
"""

import yfinance as yf
import pandas as pd
from datetime import datetime
import os

# Configuration
START_DATE = '2020-01-01'
END_DATE = datetime.today().strftime('%Y-%m-%d')
DATA_DIR = 'data/additional_data'

# Primary tickers (for reference)
PRIMARY_TICKERS = ['NVDA', 'AAPL', 'GOOGL']

# Market Indices
INDICES = {
    '^GSPC': 'S&P 500',
    '^IXIC': 'NASDAQ Composite',
    '^VIX': 'VIX (Volatility Index)',
    '^DJI': 'Dow Jones Industrial Average'
}

# Competitor Stocks
COMPETITORS = {
    'MSFT': 'Microsoft',
    'AMZN': 'Amazon',
    'META': 'Meta (Facebook)',
    'TSLA': 'Tesla',
    'NFLX': 'Netflix',
    'AMD': 'AMD',
    'INTC': 'Intel',
    'ORCL': 'Oracle'
}

# Sector ETFs
SECTOR_ETFS = {
    'XLK': 'Technology Select Sector SPDR',
    'QQQ': 'Invesco QQQ Trust (NASDAQ-100)',
    'VGT': 'Vanguard Information Technology ETF',
    'SOXX': 'iShares Semiconductor ETF'
}

def create_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

def download_ticker_data(ticker, name, category):
    """Download historical data for a given ticker"""
    print(f"\nDownloading {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        df = stock.history(start=START_DATE, end=END_DATE)

        if df.empty:
            print(f"⚠ No data available for {ticker}")
            return None

        # Add metadata
        df['Ticker'] = ticker
        df['Name'] = name
        df['Category'] = category

        # Reset index
        df.reset_index(inplace=True)

        # Save to CSV
        filename = f"{DATA_DIR}/{ticker.replace('^', '')}_data.csv"
        df.to_csv(filename, index=False)
        print(f"✓ Saved {len(df)} records to {filename}")

        return df

    except Exception as e:
        print(f"✗ Error downloading {ticker}: {str(e)}")
        return None

def download_analyst_recommendations(ticker, name):
    """Download analyst recommendations for a ticker"""
    print(f"\nFetching analyst recommendations for {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        recommendations = stock.recommendations

        if recommendations is not None and not recommendations.empty:
            recommendations['Ticker'] = ticker
            recommendations['Company'] = name
            recommendations.reset_index(inplace=True)

            filename = f"{DATA_DIR}/{ticker}_analyst_recommendations.csv"
            recommendations.to_csv(filename, index=False)
            print(f"✓ Saved {len(recommendations)} recommendations to {filename}")
            return recommendations
        else:
            print(f"⚠ No analyst recommendations available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching recommendations for {ticker}: {str(e)}")
        return None

def download_institutional_holders(ticker, name):
    """Download institutional ownership data"""
    print(f"\nFetching institutional holders for {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        institutions = stock.institutional_holders

        if institutions is not None and not institutions.empty:
            institutions['Ticker'] = ticker
            institutions['Company'] = name

            filename = f"{DATA_DIR}/{ticker}_institutional_holders.csv"
            institutions.to_csv(filename, index=False)
            print(f"✓ Saved {len(institutions)} institutional holders to {filename}")
            return institutions
        else:
            print(f"⚠ No institutional holder data available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching institutional holders for {ticker}: {str(e)}")
        return None

def download_insider_transactions(ticker, name):
    """Download insider trading data"""
    print(f"\nFetching insider transactions for {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        insiders = stock.insider_transactions

        if insiders is not None and not insiders.empty:
            insiders['Ticker'] = ticker
            insiders['Company'] = name
            insiders.reset_index(inplace=True)

            filename = f"{DATA_DIR}/{ticker}_insider_transactions.csv"
            insiders.to_csv(filename, index=False)
            print(f"✓ Saved {len(insiders)} insider transactions to {filename}")
            return insiders
        else:
            print(f"⚠ No insider transaction data available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching insider transactions for {ticker}: {str(e)}")
        return None

def download_options_data(ticker, name):
    """Download options data (current available dates)"""
    print(f"\nFetching options data for {name} ({ticker})...")

    try:
        stock = yf.Ticker(ticker)
        options_dates = stock.options

        if options_dates and len(options_dates) > 0:
            # Get the nearest expiration date
            nearest_date = options_dates[0]
            options_chain = stock.option_chain(nearest_date)

            # Save calls and puts
            calls_filename = f"{DATA_DIR}/{ticker}_options_calls_{nearest_date}.csv"
            puts_filename = f"{DATA_DIR}/{ticker}_options_puts_{nearest_date}.csv"

            options_chain.calls.to_csv(calls_filename, index=False)
            options_chain.puts.to_csv(puts_filename, index=False)

            print(f"✓ Saved options data for expiration {nearest_date}")
            return True
        else:
            print(f"⚠ No options data available for {ticker}")
            return None

    except Exception as e:
        print(f"✗ Error fetching options for {ticker}: {str(e)}")
        return None

def main():
    """Main execution function"""
    print("=" * 70)
    print("VP Analytics Project - Additional Data Collection")
    print("=" * 70)
    print(f"Date range: {START_DATE} to {END_DATE}")

    create_data_directory()

    all_price_data = []

    # 1. Download Market Indices
    print("\n" + "=" * 70)
    print("SECTION 1: MARKET INDICES")
    print("=" * 70)

    for ticker, name in INDICES.items():
        df = download_ticker_data(ticker, name, 'Market Index')
        if df is not None:
            all_price_data.append(df)

    # 2. Download Competitor Stocks
    print("\n" + "=" * 70)
    print("SECTION 2: COMPETITOR STOCKS")
    print("=" * 70)

    for ticker, name in COMPETITORS.items():
        df = download_ticker_data(ticker, name, 'Competitor')
        if df is not None:
            all_price_data.append(df)

    # 3. Download Sector ETFs
    print("\n" + "=" * 70)
    print("SECTION 3: SECTOR ETFs")
    print("=" * 70)

    for ticker, name in SECTOR_ETFS.items():
        df = download_ticker_data(ticker, name, 'Sector ETF')
        if df is not None:
            all_price_data.append(df)

    # 4. Download Analyst Recommendations (Primary + Competitors)
    print("\n" + "=" * 70)
    print("SECTION 4: ANALYST RECOMMENDATIONS")
    print("=" * 70)

    all_tickers = {**{t: t for t in PRIMARY_TICKERS}, **COMPETITORS}
    for ticker, name in all_tickers.items():
        download_analyst_recommendations(ticker, name)

    # 5. Download Institutional Ownership (Primary stocks only)
    print("\n" + "=" * 70)
    print("SECTION 5: INSTITUTIONAL OWNERSHIP")
    print("=" * 70)

    for ticker in PRIMARY_TICKERS:
        download_institutional_holders(ticker, ticker)

    # 6. Download Insider Transactions (Primary stocks only)
    print("\n" + "=" * 70)
    print("SECTION 6: INSIDER TRANSACTIONS")
    print("=" * 70)

    for ticker in PRIMARY_TICKERS:
        download_insider_transactions(ticker, ticker)

    # 7. Download Options Data (Primary stocks only)
    print("\n" + "=" * 70)
    print("SECTION 7: OPTIONS DATA (SNAPSHOT)")
    print("=" * 70)

    for ticker in PRIMARY_TICKERS:
        download_options_data(ticker, ticker)

    # Create combined price dataset
    if all_price_data:
        print("\n" + "=" * 70)
        print("Creating Combined Datasets")
        print("=" * 70)

        combined = pd.concat(all_price_data, ignore_index=True)
        combined_filename = f"{DATA_DIR}/combined_additional_price_data.csv"
        combined.to_csv(combined_filename, index=False)
        print(f"\n✓ Combined price data saved to {combined_filename}")
        print(f"Total records: {len(combined)}")

    print("\n" + "=" * 70)
    print("Additional data collection complete!")
    print("=" * 70)
    print("\nNote: Some data types may have limited availability via yfinance.")
    print("For more comprehensive data, consider:")
    print("  • Google Trends (use pytrends library)")
    print("  • News sentiment (use NewsAPI or similar)")
    print("  • SEC EDGAR filings (use sec-api or manual download)")

if __name__ == "__main__":
    main()
