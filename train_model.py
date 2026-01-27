<<<<<<< HEAD
import torch
import torch.nn as nn
import numpy as np
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from models.lstm_model import LSTMStockPredictor
import joblib
from datetime import datetime

def prepare_data(ticker='AAPL', seq_length=60, train_split=0.8):
    """Download and prepare stock data for training"""
    print(f"📥 Downloading {ticker} data from Yahoo Finance...")
    
    # Download historical data (5 years)
    stock = yf.Ticker(ticker)
    df = stock.history(period='5y')
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker}")
    
    # Use Close prices
    prices = df['Close'].values.reshape(-1, 1)
    
    # Normalize the data
    scaler = MinMaxScaler(feature_range=(0, 1))
    prices_scaled = scaler.fit_transform(prices)
    
    # Save scaler for later use in predictions
    joblib.dump(scaler, 'models/scaler.pkl')
    print("✅ Scaler saved to models/scaler.pkl")
    
    # Create sequences
    X, y = [], []
    for i in range(seq_length, len(prices_scaled)):
        X.append(prices_scaled[i-seq_length:i])
        y.append(prices_scaled[i])
    
    X = np.array(X)
    y = np.array(y)
    
    # Split into train and test
    split_idx = int(len(X) * train_split)
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    return X_train, y_train, X_test, y_test, scaler

def train_model(ticker='AAPL', epochs=50, batch_size=32, learning_rate=0.001):
    """Train LSTM model on stock data"""
    
    # Prepare data
    X_train, y_train, X_test, y_test, scaler = prepare_data(ticker)
    
    # Convert to PyTorch tensors
    X_train = torch.FloatTensor(X_train)
    y_train = torch.FloatTensor(y_train)
    X_test = torch.FloatTensor(X_test)
    y_test = torch.FloatTensor(y_test)
    
    print(f"📊 Training data shape: {X_train.shape}")
    print(f"📊 Testing data shape: {X_test.shape}")
    
    # Initialize model
    model = LSTMStockPredictor(input_size=1, hidden_size=50, num_layers=2)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    
    # Training loop
    print(f"\n🚀 Starting training for {epochs} epochs...")
    model.train()
    
    for epoch in range(epochs):
        total_loss = 0
        
        # Mini-batch training
        for i in range(0, len(X_train), batch_size):
            batch_X = X_train[i:i+batch_size]
            batch_y = y_train[i:i+batch_size]
            
            # Forward pass
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            
            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
        
        avg_loss = total_loss / (len(X_train) / batch_size)
        
        if (epoch + 1) % 10 == 0:
            # Evaluate on test set
            model.eval()
            with torch.no_grad():
                test_pred = model(X_test)
                test_loss = criterion(test_pred, y_test).item()
            model.train()
            
            print(f"Epoch [{epoch+1}/{epochs}] - Train Loss: {avg_loss:.6f}, Test Loss: {test_loss:.6f}")
    
    # Save the trained model
    model_path = 'models/lstm_stock_model.pth'
    torch.save(model.state_dict(), model_path)
    print(f"\n✅ Model saved to {model_path}")
    
    # Final evaluation
    model.eval()
    with torch.no_grad():
        train_pred = model(X_train)
        test_pred = model(X_test)
        
        train_loss = criterion(train_pred, y_train).item()
        test_loss = criterion(test_pred, y_test).item()
        
        print(f"\n📈 Final Results:")
        print(f"   Training Loss: {train_loss:.6f}")
        print(f"   Testing Loss: {test_loss:.6f}")
    
    return model

if __name__ == '__main__':
    print("=" * 60)
    print("🔮 Stock Price Prediction - LSTM Model Training")
    print("=" * 60)
    
    # Train on AAPL data
    model = train_model(ticker='AAPL', epochs=50, batch_size=32, learning_rate=0.001)
    
    print("\n✨ Training completed successfully!")
    print("🎯 You can now use this model for real-time predictions")
=======
import torch
import torch.nn as nn
import numpy as np
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from models.lstm_model import LSTMStockPredictor
import joblib
from datetime import datetime

def prepare_data(ticker='AAPL', seq_length=60, train_split=0.8):
    """Download and prepare stock data for training"""
    print(f"📥 Downloading {ticker} data from Yahoo Finance...")
    
    # Download historical data (5 years)
    stock = yf.Ticker(ticker)
    df = stock.history(period='5y')
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker}")
    
    # Use Close prices
    prices = df['Close'].values.reshape(-1, 1)
    
    # Normalize the data
    scaler = MinMaxScaler(feature_range=(0, 1))
    prices_scaled = scaler.fit_transform(prices)
    
    # Save scaler for later use in predictions
    joblib.dump(scaler, 'models/scaler.pkl')
    print("✅ Scaler saved to models/scaler.pkl")
    
    # Create sequences
    X, y = [], []
    for i in range(seq_length, len(prices_scaled)):
        X.append(prices_scaled[i-seq_length:i])
        y.append(prices_scaled[i])
    
    X = np.array(X)
    y = np.array(y)
    
    # Split into train and test
    split_idx = int(len(X) * train_split)
    X_train, X_test = X[:split_idx], X[split_idx:]
    y_train, y_test = y[:split_idx], y[split_idx:]
    
    return X_train, y_train, X_test, y_test, scaler

def train_model(ticker='AAPL', epochs=50, batch_size=32, learning_rate=0.001):
    """Train LSTM model on stock data"""
    
    # Prepare data
    X_train, y_train, X_test, y_test, scaler = prepare_data(ticker)
    
    # Convert to PyTorch tensors
    X_train = torch.FloatTensor(X_train)
    y_train = torch.FloatTensor(y_train)
    X_test = torch.FloatTensor(X_test)
    y_test = torch.FloatTensor(y_test)
    
    print(f"📊 Training data shape: {X_train.shape}")
    print(f"📊 Testing data shape: {X_test.shape}")
    
    # Initialize model
    model = LSTMStockPredictor(input_size=1, hidden_size=50, num_layers=2)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    
    # Training loop
    print(f"\n🚀 Starting training for {epochs} epochs...")
    model.train()
    
    for epoch in range(epochs):
        total_loss = 0
        
        # Mini-batch training
        for i in range(0, len(X_train), batch_size):
            batch_X = X_train[i:i+batch_size]
            batch_y = y_train[i:i+batch_size]
            
            # Forward pass
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            
            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
        
        avg_loss = total_loss / (len(X_train) / batch_size)
        
        if (epoch + 1) % 10 == 0:
            # Evaluate on test set
            model.eval()
            with torch.no_grad():
                test_pred = model(X_test)
                test_loss = criterion(test_pred, y_test).item()
            model.train()
            
            print(f"Epoch [{epoch+1}/{epochs}] - Train Loss: {avg_loss:.6f}, Test Loss: {test_loss:.6f}")
    
    # Save the trained model
    model_path = 'models/lstm_stock_model.pth'
    torch.save(model.state_dict(), model_path)
    print(f"\n✅ Model saved to {model_path}")
    
    # Final evaluation
    model.eval()
    with torch.no_grad():
        train_pred = model(X_train)
        test_pred = model(X_test)
        
        train_loss = criterion(train_pred, y_train).item()
        test_loss = criterion(test_pred, y_test).item()
        
        print(f"\n📈 Final Results:")
        print(f"   Training Loss: {train_loss:.6f}")
        print(f"   Testing Loss: {test_loss:.6f}")
    
    return model

if __name__ == '__main__':
    print("=" * 60)
    print("🔮 Stock Price Prediction - LSTM Model Training")
    print("=" * 60)
    
    # Train on AAPL data
    model = train_model(ticker='AAPL', epochs=50, batch_size=32, learning_rate=0.001)
    
    print("\n✨ Training completed successfully!")
    print("🎯 You can now use this model for real-time predictions")
>>>>>>> 8d7f1a944ae85f9412435f4bd5481e467fadb847
