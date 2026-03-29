"""
Macroeconomic Data Collection Script
Collects inflation, interest rates, and GDP data from FRED API
"""

import pandas as pd
from datetime import datetime
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration
FRED_API_KEY = os.getenv('FRED_API_KEY', 'YOUR_FRED_API_KEY_HERE')
START_DATE = '2020-01-01'
END_DATE = datetime.today().strftime('%Y-%m-%d')
DATA_DIR = 'data'

# FRED Series IDs for key macroeconomic indicators
MACRO_INDICATORS = {
    'CPIAUCSL': 'CPI (Consumer Price Index - Inflation)',
    'FEDFUNDS': 'Federal Funds Rate (Interest Rate)',
    'GDP': 'GDP (Gross Domestic Product)',
    'UNRATE': 'Unemployment Rate',
    'PCE': 'Personal Consumption Expenditures',
    'T10Y2Y': 'Treasury Yield Spread (10Y-2Y)'
}

def create_data_directory():
    """Create data directory if it doesn't exist"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        print(f"Created directory: {DATA_DIR}")

def download_fred_series(series_id, series_name):
    """Download a specific economic indicator from FRED"""
    if FRED_API_KEY == 'YOUR_FRED_API_KEY_HERE':
        print(f"\n⚠ WARNING: Please set your FRED API key in the script")
        print("Get a free key at: https://fred.stlouisfed.org/docs/api/api_key.html")
        return None

    print(f"\nDownloading {series_name} ({series_id})...")

    try:
        # FRED API endpoint
        url = f"https://api.stlouisfed.org/fred/series/observations"
        params = {
            'series_id': series_id,
            'api_key': FRED_API_KEY,
            'file_type': 'json',
            'observation_start': START_DATE,
            'observation_end': END_DATE
        }

        # Make request
        response = requests.get(url, params=params)
        response.raise_for_status()

        # Parse response
        data = response.json()
        observations = data.get('observations', [])

        # Convert to DataFrame
        df = pd.DataFrame(observations)
        df = df[['date', 'value']]
        df.columns = ['Date', series_id]
        df['Date'] = pd.to_datetime(df['Date'])
        df[series_id] = pd.to_numeric(df[series_id], errors='coerce')

        # Save to CSV
        filename = f"{DATA_DIR}/{series_id}_macro_data.csv"
        df.to_csv(filename, index=False)
        print(f"✓ Saved {len(df)} records to {filename}")

        return df

    except requests.exceptions.RequestException as e:
        print(f"✗ Error downloading {series_id}: {str(e)}")
        return None
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return None

def create_combined_macro_dataset(dataframes):
    """Combine all macro indicators into one dataset"""
    if not dataframes:
        print("No data to combine")
        return

    # Merge all dataframes on Date
    combined = dataframes[0]
    for df in dataframes[1:]:
        combined = pd.merge(combined, df, on='Date', how='outer')

    # Sort by date
    combined = combined.sort_values('Date')

    # Save combined dataset
    filename = f"{DATA_DIR}/combined_macro_data.csv"
    combined.to_csv(filename, index=False)
    print(f"\n✓ Combined macro dataset saved to {filename}")
    print(f"Total records: {len(combined)}")
    print(f"Date range: {combined['Date'].min()} to {combined['Date'].max()}")

    return combined

def main():
    """Main execution function"""
    print("=" * 60)
    print("VP Analytics Project - Macroeconomic Data Collection")
    print("=" * 60)
    print(f"Date range: {START_DATE} to {END_DATE}")
    print(f"Data source: FRED (Federal Reserve Economic Data)")

    # Check API key
    if FRED_API_KEY == 'YOUR_FRED_API_KEY_HERE':
        print("\n" + "!" * 60)
        print("IMPORTANT: You need to set up your FRED API key")
        print("!" * 60)
        print("\nSteps:")
        print("1. Visit: https://fred.stlouisfed.org/")
        print("2. Create a free account")
        print("3. Get your API key from: https://fred.stlouisfed.org/docs/api/api_key.html")
        print("4. Replace 'YOUR_FRED_API_KEY_HERE' in this script with your key")
        print("\n" + "!" * 60)
        return

    # Create data directory
    create_data_directory()

    print("\nIndicators to download:")
    for series_id, description in MACRO_INDICATORS.items():
        print(f"  • {description}")

    # Download data for each indicator
    dataframes = []
    for series_id, series_name in MACRO_INDICATORS.items():
        df = download_fred_series(series_id, series_name)
        if df is not None:
            dataframes.append(df)

    # Create combined dataset
    if dataframes:
        combined = create_combined_macro_dataset(dataframes)

        # Display summary
        print("\n" + "=" * 60)
        print("Data Summary")
        print("=" * 60)
        for series_id, series_name in MACRO_INDICATORS.items():
            if series_id in combined.columns:
                print(f"\n{series_name}:")
                print(f"  Non-null values: {combined[series_id].notna().sum()}")
                print(f"  Range: {combined[series_id].min():.2f} to {combined[series_id].max():.2f}")

    print("\n" + "=" * 60)
    print("Macroeconomic data collection complete!")
    print("=" * 60)

if __name__ == "__main__":
    main()
