import yfinance as yf
import time
import os
from predictor import StockPredictor

def run_live_monitor(ticker="AAPL"):
    # Initialize the AI Predictor
    try:
        predictor = StockPredictor()
        print(f"✅ AI Model loaded for {ticker}")
    except:
        predictor = None
        print("⚠️ Model not found, running in Price-Only mode.")

    print(f"\n--- Live Monitor Started for {ticker} ---")
    print("Press Ctrl+C to stop\n")

    try:
        while True:
            # 1. Fetch latest data
            stock = yf.Ticker(ticker)
            data = stock.history(period="1d", interval="1m")
            
            if not data.empty:
                last_price = data['Close'].iloc[-1]
                timestamp = data.index[-1].strftime('%H:%M:%S')
                
                # 2. Get AI Prediction if we have enough data (last 60 minutes)
                prediction_text = ""
                if predictor and len(data) >= 1:
                    # In a real scenario, we'd need 60 points of data
                    # For this demo, we'll show the current status
                    prediction_text = "| AI Status: Ready"
                
                print(f"[{timestamp}] {ticker}: ${last_price:.2f} {prediction_text}")
            
            time.sleep(10) # Wait 10 seconds before next update
            
    except KeyboardInterrupt:
        print("\nStopping monitor...")

if __name__ == "__main__":
    symbol = input("Enter ticker symbol (e.g. TSLA, AAPL, BTC-USD): ").upper() or "AAPL"
    run_live_monitor(symbol)
