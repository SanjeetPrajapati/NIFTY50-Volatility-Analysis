import yfinance as yf
import pandas as pd
from datetime import date, timedelta

nifty50_stocks = [
    'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'ICICIBANK.NS', 'INFY.NS',
    'HINDUNILVR.NS', 'BHARTIARTL.NS', 'ITC.NS', 'SBIN.NS', 'LICI.NS',
    'BAJFINANCE.NS', 'HCLTECH.NS', 'KOTAKBANK.NS', 'LT.NS', 'ASIANPAINT.NS',
    'MARUTI.NS', 'AXISBANK.NS', 'SUNPHARMA.NS', 'TITAN.NS', 'ONGC.NS',
    'ULTRACEMCO.NS', 'NTPC.NS', 'ADANIENT.NS', 'WIPRO.NS', 'TATAMOTORS.NS',
    'POWERGRID.NS', 'JSWSTEEL.NS', 'BAJAJFINSV.NS', 'ADANIGREEN.NS',
    'COALINDIA.NS', 'NESTLEIND.NS', 'GRASIM.NS', 'TATASTEEL.NS',
    'M&M.NS', 'IOC.NS', 'HINDALCO.NS', 'TECHM.NS', 'INDUSINDBK.NS',
    'CIPLA.NS', 'BRITANNIA.NS', 'ADANIPORTS.NS', 'DRREDDY.NS', 'BAJAJ-AUTO.NS',
    'SHRIRAMFIN.NS', 'BPCL.NS', 'EICHERMOT.NS', 'HEROMOTOCO.NS', 'DIVISLAB.NS',
    'APOLLOHOSP.NS', 'LTIM.NS'
]

today = date.today()
week_ago = today - timedelta(days=7)

print("Fetching recent stock data for NIFTY 50...")

try:
    data = yf.download(
        tickers=' '.join(nifty50_stocks),
        start=week_ago,
        end=today,
        progress=False,
        auto_adjust=False
    )
except Exception as e:
    print(f"Error fetching data: {e}")
    exit()

if data.empty:
    print("No data received. Check your connection or date range.")
    exit()

recent_data = data.tail(5)

try:
    intraday_volatility = (recent_data['High'] - recent_data['Low']) / recent_data['Open']
except KeyError:
    print("OHLC columns missing in the data.")
    exit()

average_volatility = intraday_volatility.mean(axis=1, skipna=True)

result = pd.DataFrame({
    'Date': average_volatility.index.strftime('%Y-%m-%d'),
    'Average Volatility': average_volatility.values
})

print("\nNIFTY 50 Average Intraday Volatility")
print("Date       | Average Volatility")
print("-----------|--------------------")
for _, row in result.iterrows():
    print(f"{row['Date']} | {row['Average Volatility']:.6f}")

result.to_csv("nifty50_intraday_volatility.csv", index=False)
print("\nResults saved to 'nifty50_intraday_volatility.csv'")
