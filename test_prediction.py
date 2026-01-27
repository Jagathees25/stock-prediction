from api_utils import get_stock_data
from predictor import StockPredictor
import numpy as np

# Set the ticker to test
ticker = 'MSFT'

print(f"=" * 50)
print(f"Testing Prediction for {ticker}")
print(f"=" * 50)

# Step 1: Get historical data
print("\n1. Fetching stock data from Yahoo Finance...")
history, hist_df = get_stock_data(ticker, period='1mo')

if not history:
    print("ERROR: Could not fetch data")
    exit()

last_price = history[-1]['price']
print(f"   ✓ Last Trading Price: ${last_price:.2f}")
print(f"   ✓ Data Points Available: {len(history)}")

# Step 2: Run LSTM Prediction
print("\n2. Running LSTM AI Model...")
try:
    predictor = StockPredictor()
    
    # Get last 60 prices
    price_sequence = [h['price'] for h in history[-60:]]
    
    # Make prediction
    predicted_price, confidence = predictor.predict_next_price(price_sequence)
    
    # Calculate direction
    direction = 'UP ↑' if predicted_price >= last_price else 'DOWN ↓'
    change_percent = ((predicted_price - last_price) / last_price) * 100
    
    print(f"   ✓ LSTM Model Loaded Successfully")
    print(f"\n{'=' * 50}")
    print(f"PREDICTION RESULTS")
    print(f"{'=' * 50}")
    print(f"Current Price:     ${last_price:.2f}")
    print(f"Predicted Price:   ${predicted_price:.2f}")
    print(f"Direction:         {direction}")
    print(f"Change:            {change_percent:+.2f}%")
    print(f"Confidence:        {confidence}%")
    print(f"{'=' * 50}")
    
except Exception as e:
    print(f"   ✗ Prediction Error: {e}")
    print("\nFalling back to simple simulation...")
    
    # Fallback simulation
    import random
    change_factor = random.uniform(0.98, 1.02)
    predicted_price = last_price * change_factor
    direction = 'UP ↑' if predicted_price >= last_price else 'DOWN ↓'
    confidence = random.randint(55, 85)
    
    print(f"\n{'=' * 50}")
    print(f"SIMULATED PREDICTION")
    print(f"{'=' * 50}")
    print(f"Current Price:     ${last_price:.2f}")
    print(f"Predicted Price:   ${predicted_price:.2f}")
    print(f"Direction:         {direction}")
    print(f"Confidence:        {confidence}%")
    print(f"{'=' * 50}")

print("\n✓ Prediction Complete!")
