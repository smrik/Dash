# Trading Dashboard User Guide

## Overview
This trading dashboard provides a daily overview of key macroeconomic indicators and market movements. It is designed for investment analysts to monitor important trading data at a glance.

## Features
- **Macroeconomic Indicators**: Track GDP growth, inflation rates, and unemployment figures
- **World Indices**: Monitor performance of major stock indices globally
- **Commodities**: Track key commodity prices and daily changes
- **Data Refresh**: Update all data with a single click

## Dashboard Sections

### 1. Macroeconomic Indicators
This section displays three key economic indicators:
- **GDP Growth (annual %)**: Shows the yearly percentage growth in gross domestic product
- **Inflation Rate (annual %)**: Displays consumer price inflation as an annual percentage
- **Unemployment Rate (%)**: Shows the percentage of the labor force that is unemployed

Each indicator includes:
- Current value prominently displayed
- Historical trend chart showing changes over time

### 2. World Indices
This section tracks major stock market indices from around the world:
- S&P 500, Dow Jones, NASDAQ (US)
- FTSE 100 (UK)
- DAX (Germany)
- CAC 40 (France)
- Nikkei 225 (Japan)
- Hang Seng (Hong Kong)

The section includes:
- Performance chart showing percentage changes over time
- Table with latest values and daily percentage changes

### 3. Commodities
This section monitors key commodities:
- Precious metals (Gold, Silver)
- Energy (Crude Oil, Natural Gas)
- Agricultural (Corn, Wheat)

The section includes:
- Performance chart showing percentage changes over time
- Table with latest values and daily percentage changes

## Using the Dashboard

### Accessing the Dashboard
The dashboard is accessible via the provided URL. It runs on a web server and can be viewed in any modern web browser.

### Refreshing Data
To update all data displayed on the dashboard:
1. Scroll to the bottom of the page
2. Click the "Refresh Data" button

### Best Practices
- Check the dashboard once per day for the latest market overview
- Pay attention to the "Last updated" timestamp at the bottom of the page
- Use the percentage change indicators to quickly identify significant market movements

## Technical Information
- Built with Python and Plotly Dash
- Data sources include FRED, Eurostat, and Yahoo Finance
- Updates daily (no real-time data)

## Customization
To add or modify indicators:
1. Edit the `dashboard_components.json` file
2. Restart the dashboard application

For more extensive modifications, the main application code is in `app.py`.
