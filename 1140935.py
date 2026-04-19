import requests
import pandas as pd
import matplotlib.pyplot as plt

import io

def scrape_mu_history():

    url = "https://www.investing.com/stock-market/us-stocks-historical-data" 
    
    
    ticker = "MU.US" 
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    stooq_url = f"https://stooq.com/q/d/l/?s={ticker}&i=d"

    print(f"正在從 Stooq 爬取 {ticker} 的歷史資料...")

    try:
        response = requests.get(stooq_url, headers=headers)
        if response.status_code != 200:
            print(f"無法取得資料，伺服器回應狀態碼：{response.status_code}")
            return

        df = pd.read_csv(io.StringIO(response.text))
        
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.sort_values('Date') 
        df.set_index('Date', inplace=True)

        print("爬取成功！資料前五筆：")
        print(df.head())
        print(f"\n總共抓取了 {len(df)} 天的資料。")

        plt.figure(figsize=(12, 6))
        plt.plot(df['Close'], label='MU Close Price', color='red')
        plt.title("Micron Technology (MU) Long-term Trend (Scraped from Stooq)")
        plt.xlabel("Year")
        plt.ylabel("Price (USD)")
        plt.grid(True)
        plt.legend()
        plt.show()

    except Exception as e:
        print(f"爬取失敗，錯誤原因: {e}")

# 執行
scrape_mu_history()