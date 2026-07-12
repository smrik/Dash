import sys
import os
from dotenv import load_dotenv
from fredapi import Fred
import json
import pandas as pd
import yfinance as yf
from datetime import datetime

# Load environment variables from .env file
# Create a .env file in the root directory and add your FRED_API_KEY to it.
# Example .env file:
# FRED_API_KEY=your_actual_api_key
load_dotenv()

# Initialize FRED API client
# IMPORTANT: Make sure you have a FRED_API_KEY in your .env file
fred_api_key = "0fc65b0c1ed972c36b130afd4f32fe2d"
fred = Fred(api_key=fred_api_key)

# Define key macroeconomic indicators to include from FRED
macro_indicators = [
    {"series_id": "GDPA", "name": "GDP Growth (annual %)", "units": "pc1"},
    {"series_id": "CPIAUCNS", "name": "Inflation, consumer prices (monthly %)", "units": "pc1"},
    {"series_id": "UNRATE", "name": "Unemployment Rate", "units": "lin"}
]

# Define world indices to track
indices = [
    {"symbol": "^GSPC", "name": "S&P 500"},
    {"symbol": "^DJI", "name": "Dow Jones Industrial Average"},
    {"symbol": "^IXIC", "name": "NASDAQ Composite"},
    {"symbol": "^FTSE", "name": "FTSE 100"},
    {"symbol": "^GDAXI", "name": "DAX"},
    {"symbol": "^FCHI", "name": "CAC 40"},
    {"symbol": "^N225", "name": "Nikkei 225"},
    {"symbol": "^HSI", "name": "Hang Seng Index"}
]

# Define commodities to track
commodities = [
    {"symbol": "GC=F", "name": "Gold"},
    {"symbol": "SI=F", "name": "Silver"},
    {"symbol": "CL=F", "name": "Crude Oil"},
    {"symbol": "NG=F", "name": "Natural Gas"},
    {"symbol": "ZC=F", "name": "Corn"},
    {"symbol": "ZW=F", "name": "Wheat"}
]

# Fetch sample data for each macroeconomic indicator
print("Fetching macroeconomic indicator data from FRED...")
macro_data = {}
for indicator in macro_indicators:
    try:
        series_id = indicator["series_id"]
        data = fred.get_series(series_id, units=indicator.get("units", "lin"))
        
        # Convert pandas Series to a dictionary
        data_dict = {}
        for date, value in data.items():
            # ignore NaN values
            if pd.isna(value):
                continue
            date_key = date.strftime('%Y-%m-%d')
            data_dict[date_key] = float(value)
            
        macro_data[indicator["series_id"]] = {
            "name": indicator["name"],
            "data": data_dict
        }
        print(f"Successfully fetched data for {indicator['name']}")
    except Exception as e:
        print(f"Error fetching data for {indicator['name']}: {e}")

# Save macro indicator data
with open('data/macro_indicators_data.json', 'w') as f:
    json.dump(macro_data, f, indent=2)

# Fetch sample data for indices
print("\nFetching index data...")
indices_data = {}
for index in indices:
    try:
        # Use yfinance to get the data
        data = yf.download(index["symbol"], period="5d")
        # Convert DataFrame to a serializable format
        data_dict = {}
        for date_str in data.index:
            # Convert datetime to string for JSON serialization
            date_key = date_str.strftime('%Y-%m-%d')
            data_dict[date_key] = {
                'Open': float(data.loc[date_str, 'Open']),
                'High': float(data.loc[date_str, 'High']),
                'Low': float(data.loc[date_str, 'Low']),
                'Close': float(data.loc[date_str, 'Close']),
                'Volume': float(data.loc[date_str, 'Volume'])
            }
        indices_data[index["symbol"]] = data_dict
        print(f"Successfully fetched data for {index['name']}")
    except Exception as e:
        print(f"Error fetching data for {index['name']}: {e}")

# Save indices data
with open('data/indices_data.json', 'w') as f:
    json.dump(indices_data, f, indent=2)

# Fetch sample data for commodities
print("\nFetching commodity data...")
commodities_data = {}
for commodity in commodities:
    try:
        # Use yfinance to get the data
        data = yf.download(commodity["symbol"], period="5d")
        # Convert DataFrame to a serializable format
        data_dict = {}
        for date_str in data.index:
            # Convert datetime to string for JSON serialization
            date_key = date_str.strftime('%Y-%m-%d')
            data_dict[date_key] = {
                'Open': float(data.loc[date_str, 'Open']),
                'High': float(data.loc[date_str, 'High']),
                'Low': float(data.loc[date_str, 'Low']),
                'Close': float(data.loc[date_str, 'Close']),
                'Volume': float(data.loc[date_str, 'Volume'])
            }
        commodities_data[commodity["symbol"]] = data_dict
        print(f"Successfully fetched data for {commodity['name']}")
    except Exception as e:
        print(f"Error fetching data for {commodity['name']}: {e}")

# Save commodities data
with open('data/commodities_data.json', 'w') as f:
    json.dump(commodities_data, f, indent=2)

print("\nData collection complete. All data saved to data directory.")

# Save the final list of indicators, indices, and commodities
final_selections = {
    "macro_indicators": macro_indicators,
    "indices": indices,
    "commodities": commodities
}

with open('data/dashboard_components.json', 'w') as f:
    json.dump(final_selections, f, indent=2)

print("Final dashboard component selections saved to data/dashboard_components.json")
