# Top stocks
import yfinance as yf
import pandas as pd 
from app.data_processing.Volatility_Making_the_big_data_frame import (ticker_name_retriever, downloader, flatten_The_tickers , NullsAndDups , returns_calculation, rolling_vol, EMA_calculator, momentum_Calculator, volume_ratio_calculator , lagged_volatility_calculator , future_volatility_calculator)
from app.pipelines.core_pipeline import process_single_stock

def top_stocks_pipeline(model = None):
    stocks = ticker_name_retriever(1)
    print("Name has been retrieved")
    tickers = downloader(stocks, 1)
    print("All have been downloaded")
    flat_tickers = flatten_The_tickers(tickers)
    print("Flattening is done")
    clean_tickers = NullsAndDups(flat_tickers)
    print("Nulls done")
    clean_tickers = returns_calculation(clean_tickers)
    print("Returns done")
    clean_tickers = rolling_vol(clean_tickers)
    print("rolling vol done")
    clean_tickers = EMA_calculator(clean_tickers)
    print("EMA done")
    clean_tickers = momentum_Calculator(clean_tickers)
    print("Momentum done")
    clean_tickers = volume_ratio_calculator(clean_tickers)
    print("Vol ratio done")
    clean_tickers = lagged_volatility_calculator(clean_tickers)
    print("lagged vol done")
    clean_tickers = future_volatility_calculator(clean_tickers)
    print("future vol done")
    results = {}
    count = 0
    for df in clean_tickers:
        print(count, "working")
        ticker = df["Ticker_Name"].iloc[0]
        result = process_single_stock(df)
        results[ticker] = result
        count+=1
    return results
    

