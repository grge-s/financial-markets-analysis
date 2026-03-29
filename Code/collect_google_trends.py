"""
Google Trends Data Collection Script
Collects search interest data for companies around earnings dates
"""

from pytrends.request import TrendReq
import pandas as pd
from datetime import datetime, timedelta
import time
import os

# Configuration
DATA_DIR = 'data/additional_data'
START_DATE = '2020-01-01'
END_DATE = datetime.today().strftime('%Y-%m-%d')

# Companies and search terms
COMPANIES = {
    'NVDA': ['NVIDIA', 'NVDA stock', 'NVIDIA earnings'],
    'AAPL': ['Apple', 'AAPL stock', 'Apple earnings', 'iPhone'],
    'GOOGL': ['Google', 'GOOGL stock', 'Google earnings', 'Alphabet']
}

def create_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

def download_trends_data(keywords, timeframe='2020-01-01 2025-10-16', geo='US'):
    """Download Google Trends data for given keywords"""
    try:
        # Initialize pytrends
        pytrends = TrendReq(hl='en-US', tz=360)

        # Build payload
        pytrends.build_payload(keywords, timeframe=timeframe, geo=geo)

        # Get interest over time
        interest_over_time = pytrends.interest_over_time()

        if not interest_over_time.empty:
            # Remove 'isPartial' column if it exists
            if 'isPartial' in interest_over_time.columns:
                interest_over_time = interest_over_time.drop(columns=['isPartial'])

            return interest_over_time
        else:
            print(f"⚠ No data available for keywords: {keywords}")
            return None

    except Exception as e:
        print(f"✗ Error downloading trends for {keywords}: {str(e)}")
        return None

def main():
    """Main execution function"""
    print("=" * 70)
    print("VP Analytics Project - Google Trends Data Collection")
    print("=" * 70)
    print(f"Date range: {START_DATE} to {END_DATE}")
    print("\nNote: Google Trends rate limits requests.")
    print("This script includes delays to avoid rate limiting.\n")

    create_data_directory()

    all_trends_data = []

    for ticker, keywords in COMPANIES.items():
        print(f"\nCollecting trends for {ticker}: {', '.join(keywords)}")

        # Download trends (max 5 keywords at a time)
        trends_df = download_trends_data(
            keywords[:5],  # Google Trends allows max 5 keywords
            timeframe=f'{START_DATE} {END_DATE}',
            geo='US'
        )

        if trends_df is not None:
            # Add ticker column
            trends_df['Ticker'] = ticker

            # Save individual file
            filename = f"{DATA_DIR}/{ticker}_google_trends.csv"
            trends_df.to_csv(filename)
            print(f"✓ Saved {len(trends_df)} records to {filename}")

            all_trends_data.append(trends_df)

        # Sleep to avoid rate limiting
        print("  Waiting 10 seconds to avoid rate limits...")
        time.sleep(10)

    # Create combined dataset
    if all_trends_data:
        print("\n" + "=" * 70)
        print("Creating Combined Trends Dataset")
        print("=" * 70)

        combined_filename = f"{DATA_DIR}/combined_google_trends.csv"

        # Note: Can't simply concat because columns differ per ticker
        # Save individual files instead
        print(f"\n✓ Individual trends files saved for each company")
        print(f"Total companies processed: {len(all_trends_data)}")

    print("\n" + "=" * 70)
    print("Google Trends data collection complete!")
    print("=" * 70)
    print("\nUsage Tips:")
    print("  • Higher values indicate greater search interest")
    print("  • Spike in searches may correlate with earnings dates or news")
    print("  • Compare search trends before/after earnings announcements")

if __name__ == "__main__":
    # Check if pytrends is installed
    try:
        from pytrends.request import TrendReq
        main()
    except ImportError:
        print("=" * 70)
        print("ERROR: pytrends library not installed")
        print("=" * 70)
        print("\nTo install pytrends, run:")
        print("  pip install pytrends")
        print("\nThen run this script again.")
        print("=" * 70)
