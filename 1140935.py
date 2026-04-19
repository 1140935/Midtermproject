import yfinance as yf
import matplotlib.pyplot as plt


def scrape_mu_history():
    
    ticker = "MU" 

    df = yf.download(ticker,period="max")
    df.sort_index()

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