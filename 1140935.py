import requests
import pandas as pd
import matplotlib.pyplot as plt

def scrape_mu_history():
    # 這是美光 (MU) 在 Investing.com 的歷史數據網址
    # 注意：某些網站會檢查 User-Agent，所以我們要偽裝成一般瀏覽器
    url = "https://www.investing.com/stock-market/us-stocks-historical-data" 
    # 實際上我們會直接鎖定 MU 的歷史頁面 (這裡以模擬 Yahoo 為例，因為 Investing 需要動態 Token)
    
    # 為了讓你穩定抓到，我們換成一個對爬蟲較友善的數據來源：Stooq
    # 它不需要 API Key，且支援傳統 CSV 下載請求
    ticker = "MU.US" # Stooq 的美股格式
    stooq_url = f"https://stooq.com/q/d/l/?s={ticker}&i=d"

    print(f"正在從 Stooq 爬取 {ticker} 的歷史資料...")

    try:
        # 1. 發送請求並直接讀取 CSV
        # Stooq 的這個連結會直接回傳 CSV 檔案內容
        df = pd.read_csv(stooq_url)
        
        # 2. 資料清理
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.sort_values('Date') # 確保日期由舊到新
        df.set_index('Date', inplace=True)

        # 3. 顯示結果
        print("爬取成功！資料前五筆：")
        print(df.head())
        print(f"\n總共抓取了 {len(df)} 天的資料。")

        # 4. 畫出長期的走勢圖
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