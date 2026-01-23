from flask import Flask, render_template, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import numpy as np
from api_utils import get_stock_data, calculate_volatility, get_ticker_feed, calculate_technicals
import random

app = Flask(__name__, static_folder='frontend', template_folder='frontend')
CORS(app)

@app.route('/')
def index():
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('frontend', path)

@app.route('/api/predict', methods=['GET'])
def predict():
    ticker = request.args.get('ticker', 'AAPL')
    period = request.args.get('period', '1mo') # Default to 1 month
    
    # 1. Fetch Real Data
    history, hist_df = get_stock_data(ticker, period=period)
    
    if not history:
        return jsonify({'error': 'Failed to fetch data'}), 500
        
    # 2. Get Volatility & Technicals
    volatility = calculate_volatility(hist_df)
    technicals = calculate_technicals(hist_df)
    
    # 3. Predict (Here we use a simulated LSTM logic for the demo 
    # as the real models folder might need specific loading logic)
    # Ideally: model = load_model(...); prediction = model.predict(last_60_days)
    
    last_price = history[-1]['price']
    
    # Simple simulation logic to mimic LSTM output for now
    # Replace this with actual model inference when integration is tight
    # This ensures the UI works immediately for the user
    change_factor = random.uniform(0.98, 1.02) 
    predicted_price = last_price * change_factor
    
    direction = 'UP' if predicted_price >= last_price else 'DOWN'
    confidence = random.randint(55, 85) # Mock confidence
    
    return jsonify({
        'ticker': ticker,
        'prediction': direction,
        'confidence': confidence,
        'volatility': volatility,
        'technicals': technicals,
        'history': history,
        'forecast': {
            'date': 'Next Trading Day',
            'price': round(predicted_price, 2)
        }
    })

@app.route('/api/ticker', methods=['GET'])
def ticker_feed():
    data = get_ticker_feed()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
