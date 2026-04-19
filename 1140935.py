import requests
import pandas as pd
import matplotlib.pyplot as plt

import io

def scrape_mu_history():
    
    ticker = "MU.US" 
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36'}
    url = f"https://query1.finance.yahoo.com/v7/finance/download/{ticker}?period1=0&period2=9999999999&interval=1d&events=history"

    response = requests.get(url, headers=headers)

    print("抓取到的資料開頭為:", response.text[:50])

    df = pd.read_csv(io.StringIO(response.text))
    df.columns = [c.strip().capitalize() for c in df.columns]

    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.sort_values('Date') 
        df.set_index('Date', inplace=True)

        print(df.head())

        plt.figure(figsize=(12, 6))
        plt.plot(df['Close'], label='MU Close Price', color='red')
        plt.title("Micron Technology (MU) Long-term Trend (Scraped from Stooq)")
        plt.xlabel("Year")
        plt.ylabel("Price (USD)")
        plt.grid(True)
        plt.legend()
        plt.show()
    else:
        print("錯誤")

# 執行
scrape_mu_history()