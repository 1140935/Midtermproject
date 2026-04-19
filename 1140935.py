import yfinance as yf
import mplfinance as mpf


def scrape_mu_history():
    
    ticker = "MU" 

    df = yf.download(ticker,period="6mo")
    df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
    df = df.sort_index()

    print(df.head())

    mpf.plot(df, type='candle', style='charles', 
             title=f'\n{ticker} Candlestick Chart',
             ylabel='Price (USD)',
             volume=True, 
             mav=(5, 20),
             figsize=(12, 8))

# 執行
scrape_mu_history()