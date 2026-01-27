import yfinance as yf
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import joblib

def load_and_preprocess(ticker="AAPL", start="2015-01-01", seq_len=60, save_scaler=True):
    print(f"📥 Downloading {ticker} data...")
    data = yf.download(ticker, start=start)
    
    prices = data[['Close']].values
    labels = (np.roll(prices, -1) > prices).astype(int)[:-1]
    prices = prices[:-1]
    
    scaler = MinMaxScaler()
    prices_scaled = scaler.fit_transform(prices)
    
    if save_scaler:
        joblib.dump(scaler, "utils/scaler.pkl")
    
    # Create sequences
    xs, ys = [], []
    for i in range(len(prices_scaled) - seq_len):
        xs.append(prices_scaled[i:i+seq_len])
        ys.append(labels[i+seq_len])
    
    return np.array(xs), np.array(ys), data.index[seq_len:-1]