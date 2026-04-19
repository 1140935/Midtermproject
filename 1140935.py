import requests
import pandas as pd
import mplfinance as mpf

import io

def scrape_mu_history():

    url = "https://www.investing.com/stock-market/us-stocks-historical-data" 
    
    
    ticker = "MU.US" 
    headers = {'User-Agent': 'Mozilla/5.0'}
    stooq_url = f"https://stooq.com/q/d/l/?s={ticker}&i=d"

    print(f"正在從 Stooq 爬取 {ticker} 的歷史資料...")

    response = requests.get(stooq_url, headers=headers)

    df = pd.read_csv(io.StringIO(response.text))
        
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

# 執行
scrape_mu_history()