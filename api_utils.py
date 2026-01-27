<<<<<<< HEAD
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def get_stock_data(ticker, period='1y'):
    """Fetch historical stock data."""
    try:
        stock = yf.Ticker(ticker)
        
        # Determine interval based on period
        interval = '1d'
        if period == '1d':
            interval = '5m'
        elif period == '5d':
            interval = '15m'
        elif period == '1mo':
            interval = '60m'
            
        hist = stock.history(period=period, interval=interval)
        
        # If not enough data, try default
        if hist.empty:
            hist = stock.history(period='1y')
        
        # Calculate daily returns for volatility (if enough data)
        # For intraday, this might be noisy, but we'll keep it simple
        if 'Close' in hist.columns:
            hist['Returns'] = hist['Close'].pct_change()
        
        # Reset index to get Date/Datetime column
        data = hist.reset_index()
        
        history = []
        for _, row in data.iterrows():
            # Handle Date vs Datetime index
            date_val = row.iloc[0] # date or datetime is usually the first column after reset_index
            
            # Format date string based on interval
            if interval in ['1m', '5m', '15m', '60m', '90m']:
                date_str = date_val.strftime('%H:%M') if hasattr(date_val, 'strftime') else str(date_val)
                # If it spans multiple days (like 5d), we might want date + time
                if period != '1d':
                     date_str = date_val.strftime('%m-%d %H:%M')
            else:
                date_str = date_val.strftime('%Y-%m-%d') if hasattr(date_val, 'strftime') else str(date_val)
                
            history.append({
                'date': date_str,
                'price': round(row['Close'], 2),
                'open': round(row['Open'], 2) if 'Open' in row else round(row['Close'], 2),
                'high': round(row['High'], 2) if 'High' in row else round(row['Close'], 2),
                'low': round(row['Low'], 2) if 'Low' in row else round(row['Close'], 2),
                'volume': row['Volume'] if 'Volume' in row else 0
            })
            
        return history, hist
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return [], None

def calculate_volatility(hist_data):
    """Calculate volatility level based on recent standard deviation."""
    if hist_data is None or len(hist_data) < 10:
        return 'moderate'
        
    # Standard deviation of returns (annualized)
    volatility = hist_data['Returns'].tail(14).std() * np.sqrt(252)
    
    if volatility > 0.4:
        return 'high'
    elif volatility < 0.15:
        return 'low'
    else:
        return 'moderate'

def calculate_technicals(df):
    """Calculate Technical Indicators: RSI, MACD."""
    if df is None or len(df) < 30:
        return {"rsi": 50, "macd": 0, "signal": 0}
    
    # RSI
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    # MACD
    exp1 = df['Close'].ewm(span=12, adjust=False).mean()
    exp2 = df['Close'].ewm(span=26, adjust=False).mean()
    macd = exp1 - exp2
    signal = macd.ewm(span=9, adjust=False).mean()
    
    return {
        "rsi": round(rsi.iloc[-1], 2),
        "macd": round(macd.iloc[-1], 2),
        "signal": round(signal.iloc[-1], 2)
    }

def get_ticker_feed():
    """Get real-time data for a list of popular stocks."""
    tickers = ['AAPL', 'TSLA', 'AMZN', 'GOOGL', 'MSFT', 'NFLX', 'NVDA']
    feed = []
    
    try:
        data = yf.download(tickers, period='1d', group_by='ticker')
        
        for ticker in tickers:
            try:
                # Handle multi-index columns if necessary
                if len(tickers) > 1:
                    close = data[ticker]['Close'].iloc[-1]
                    open_price = data[ticker]['Open'].iloc[-1]
                else:
                    close = data['Close'].iloc[-1]
                    open_price = data['Open'].iloc[-1]
                
                change = ((close - open_price) / open_price) * 100
                
                feed.append({
                    'symbol': ticker,
                    'price': round(close, 2),
                    'change': round(change, 2),
                    'direction': 'UP' if change >= 0 else 'DOWN'
                })
            except:
                continue
                
    except Exception as e:
        print(f"Error fetching ticker feed: {e}")
        
    return feed
=======
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def get_stock_data(ticker, period='1y'):
    """Fetch historical stock data."""
    try:
        stock = yf.Ticker(ticker)
        
        # Determine interval based on period
        interval = '1d'
        if period == '1d':
            interval = '5m'
        elif period == '5d':
            interval = '15m'
        elif period == '1mo':
            interval = '60m'
            
        hist = stock.history(period=period, interval=interval)
        
        # If not enough data, try default
        if hist.empty:
            hist = stock.history(period='1y')
        
        # Calculate daily returns for volatility (if enough data)
        # For intraday, this might be noisy, but we'll keep it simple
        if 'Close' in hist.columns:
            hist['Returns'] = hist['Close'].pct_change()
        
        # Reset index to get Date/Datetime column
        data = hist.reset_index()
        
        history = []
        for _, row in data.iterrows():
            # Handle Date vs Datetime index
            date_val = row.iloc[0] # date or datetime is usually the first column after reset_index
            
            # Format date string based on interval
            if interval in ['1m', '5m', '15m', '60m', '90m']:
                date_str = date_val.strftime('%H:%M') if hasattr(date_val, 'strftime') else str(date_val)
                # If it spans multiple days (like 5d), we might want date + time
                if period != '1d':
                     date_str = date_val.strftime('%m-%d %H:%M')
            else:
                date_str = date_val.strftime('%Y-%m-%d') if hasattr(date_val, 'strftime') else str(date_val)
                
            history.append({
                'date': date_str,
                'price': round(row['Close'], 2),
                'open': round(row['Open'], 2) if 'Open' in row else round(row['Close'], 2),
                'high': round(row['High'], 2) if 'High' in row else round(row['Close'], 2),
                'low': round(row['Low'], 2) if 'Low' in row else round(row['Close'], 2),
                'volume': row['Volume'] if 'Volume' in row else 0
            })
            
        return history, hist
    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        return [], None

def calculate_volatility(hist_data):
    """Calculate volatility level based on recent standard deviation."""
    if hist_data is None or len(hist_data) < 10:
        return 'moderate'
        
    # Standard deviation of returns (annualized)
    volatility = hist_data['Returns'].tail(14).std() * np.sqrt(252)
    
    if volatility > 0.4:
        return 'high'
    elif volatility < 0.15:
        return 'low'
    else:
        return 'moderate'

def calculate_technicals(df):
    """Calculate Technical Indicators: RSI, MACD."""
    if df is None or len(df) < 30:
        return {"rsi": 50, "macd": 0, "signal": 0}
    
    # RSI
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    # MACD
    exp1 = df['Close'].ewm(span=12, adjust=False).mean()
    exp2 = df['Close'].ewm(span=26, adjust=False).mean()
    macd = exp1 - exp2
    signal = macd.ewm(span=9, adjust=False).mean()
    
    return {
        "rsi": round(rsi.iloc[-1], 2),
        "macd": round(macd.iloc[-1], 2),
        "signal": round(signal.iloc[-1], 2)
    }

def get_ticker_feed():
    """Get real-time data for a list of popular stocks."""
    tickers = ['AAPL', 'TSLA', 'AMZN', 'GOOGL', 'MSFT', 'NFLX', 'NVDA']
    feed = []
    
    try:
        data = yf.download(tickers, period='1d', group_by='ticker')
        
        for ticker in tickers:
            try:
                # Handle multi-index columns if necessary
                if len(tickers) > 1:
                    close = data[ticker]['Close'].iloc[-1]
                    open_price = data[ticker]['Open'].iloc[-1]
                else:
                    close = data['Close'].iloc[-1]
                    open_price = data['Open'].iloc[-1]
                
                change = ((close - open_price) / open_price) * 100
                
                feed.append({
                    'symbol': ticker,
                    'price': round(close, 2),
                    'change': round(change, 2),
                    'direction': 'UP' if change >= 0 else 'DOWN'
                })
            except:
                continue
                
    except Exception as e:
        print(f"Error fetching ticker feed: {e}")
        
    return feed
>>>>>>> 8d7f1a944ae85f9412435f4bd5481e467fadb847
