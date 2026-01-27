<<<<<<< HEAD
import torch
import numpy as np
import joblib
from models.lstm_model import LSTMStockPredictor
from sklearn.preprocessing import MinMaxScaler

class StockPredictor:
    def __init__(self, model_path='models/lstm_stock_model.pth', scaler_path='models/scaler.pkl'):
        self.model = LSTMStockPredictor(input_size=1, hidden_size=50, num_layers=2)
        self.model.load_state_dict(torch.load(model_path, weights_only=True))
        self.model.eval()
        self.scaler = joblib.load(scaler_path)
        
    def predict_next_price(self, price_sequence):
        """
        Predict the next price given a sequence of historical prices
        
        Args:
            price_sequence: List or array of last 60 closing prices
            
        Returns:
            predicted_price: The predicted next closing price
            confidence: Confidence score (0-100)
        """
        # Normalize the input sequence
        price_array = np.array(price_sequence).reshape(-1, 1)
        price_scaled = self.scaler.transform(price_array)
        
        # Prepare input for LSTM (batch_size=1, seq_len=60, features=1)
        X = torch.FloatTensor(price_scaled).unsqueeze(0)
        
        # Make prediction
        with torch.no_grad():
            prediction_scaled = self.model(X).numpy()
        
        # Inverse transform to get actual price
        predicted_price = self.scaler.inverse_transform(prediction_scaled)[0][0]
        
        # Calculate confidence based on recent price volatility
        recent_volatility = np.std(price_sequence[-10:]) / np.mean(price_sequence[-10:])
        confidence = max(50, min(95, int((1 - recent_volatility * 10) * 100)))
        
        return float(predicted_price), confidence
=======
import torch
import numpy as np
import joblib
from models.lstm_model import LSTMStockPredictor
from sklearn.preprocessing import MinMaxScaler

class StockPredictor:
    def __init__(self, model_path='models/lstm_stock_model.pth', scaler_path='models/scaler.pkl'):
        self.model = LSTMStockPredictor(input_size=1, hidden_size=50, num_layers=2)
        self.model.load_state_dict(torch.load(model_path, weights_only=True))
        self.model.eval()
        self.scaler = joblib.load(scaler_path)
        
    def predict_next_price(self, price_sequence):
        """
        Predict the next price given a sequence of historical prices
        
        Args:
            price_sequence: List or array of last 60 closing prices
            
        Returns:
            predicted_price: The predicted next closing price
            confidence: Confidence score (0-100)
        """
        # Normalize the input sequence
        price_array = np.array(price_sequence).reshape(-1, 1)
        price_scaled = self.scaler.transform(price_array)
        
        # Prepare input for LSTM (batch_size=1, seq_len=60, features=1)
        X = torch.FloatTensor(price_scaled).unsqueeze(0)
        
        # Make prediction
        with torch.no_grad():
            prediction_scaled = self.model(X).numpy()
        
        # Inverse transform to get actual price
        predicted_price = self.scaler.inverse_transform(prediction_scaled)[0][0]
        
        # Calculate confidence based on recent price volatility
        recent_volatility = np.std(price_sequence[-10:]) / np.mean(price_sequence[-10:])
        confidence = max(50, min(95, int((1 - recent_volatility * 10) * 100)))
        
        return float(predicted_price), confidence
>>>>>>> 8d7f1a944ae85f9412435f4bd5481e467fadb847
