# NIFTY 50 Volatility Analysis

This project calculates the average intraday volatility for all NIFTY 50 stocks over the last 5 trading days using Python and the `yfinance` library.

## Project Overview

Intraday volatility measures how much a stock’s price fluctuates during a single trading day. This analysis fetches historical data for all NIFTY 50 stocks, calculates the daily volatility for each stock, and then averages it across all stocks to provide insights into short-term market activity.

## How It Works

- Fetches historical Open, High, Low, Close (OHLC) data for all NIFTY 50 companies using `yfinance`.
- Calculates the intraday volatility for each stock as the difference between the high and low prices divided by the opening price.
- Computes the average volatility across all stocks for each trading day.
- Displays results in a table and saves them as a CSV file named `nifty50_intraday_volatility.csv`.

## Requirements

- Python 3.x  
- Python libraries:  
  ```bash
  pip install yfinance pandas
