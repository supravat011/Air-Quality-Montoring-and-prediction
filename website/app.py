from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend access

# Global model variable
model = None

def train_model():
    """Train the Random Forest model with synthetic data"""
    print("Training model...")
    
    # Generate synthetic air quality data
    months = ["January", "February", "March", "April", "May"]
    np.random.seed(42)
    
    data = {
        "Month": months,
        "CO2": np.random.uniform(400, 1000, size=5).round(3),
        "NO2": np.random.uniform(0.01, 0.2, size=5).round(3),
        "SO2": np.random.uniform(0.01, 0.5, size=5).round(3),
        "PM2.5": np.random.uniform(0.01, 0.05, size=5).round(3),
        "AQI_CO": np.random.uniform(0, 150, size=5).round(2),
        "AQI_NO2": np.random.uniform(0, 200, size=5).round(2),
        "AQI_SO2": np.random.uniform(0, 150, size=5).round(2),
    }
    
    df = pd.DataFrame(data)
    df['Month'] = pd.Categorical(df['Month']).codes
    
    # Prepare features and targets
    X = df[["Month", "CO2", "NO2", "SO2", "PM2.5"]]
    y = df[["AQI_CO", "AQI_NO2", "AQI_SO2"]]
    
    # Train model
    trained_model = RandomForestRegressor(n_estimators=100, random_state=0)
    trained_model.fit(X, y)
    
    print("Model trained successfully!")
    return trained_model

def load_or_train_model():
    """Load existing model or train a new one"""
    global model
    
    model_path = 'aqi_model.pkl'
    
    if os.path.exists(model_path):
        print("Loading existing model...")
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
        print("Model loaded successfully!")
    else:
        model = train_model()
        # Save the model
        with open(model_path, 'wb') as f:
            pickle.dump(model, f)
        print("Model saved to disk!")

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        "message": "Air Quality Prediction API",
        "version": "1.0",
        "endpoints": {
            "/predict": "POST - Get AQI predictions",
            "/health": "GET - Check API health"
        }
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Predict AQI values based on input parameters"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate input
        required_fields = ['co2', 'no2', 'so2', 'pm25']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Extract values
        co2 = float(data['co2'])
        no2 = float(data['no2'])
        so2 = float(data['so2'])
        pm25 = float(data['pm25'])
        
        # Validate ranges
        if not (400 <= co2 <= 1000):
            return jsonify({"error": "CO2 must be between 400 and 1000 ppm"}), 400
        if not (0.01 <= no2 <= 0.2):
            return jsonify({"error": "NO2 must be between 0.01 and 0.2 ppm"}), 400
        if not (0.01 <= so2 <= 0.5):
            return jsonify({"error": "SO2 must be between 0.01 and 0.5 ppm"}), 400
        if not (0.01 <= pm25 <= 0.05):
            return jsonify({"error": "PM2.5 must be between 0.01 and 0.05 mg/m³"}), 400
        
        # Prepare input for prediction
        # Using month 5 (June) as default for predictions
        input_data = pd.DataFrame({
            "Month": [5],
            "CO2": [co2],
            "NO2": [no2],
            "SO2": [so2],
            "PM2.5": [pm25]
        })
        
        # Make prediction
        prediction = model.predict(input_data)
        
        # Format response
        result = {
            "aqi_co": round(float(prediction[0][0]), 2),
            "aqi_no2": round(float(prediction[0][1]), 2),
            "aqi_so2": round(float(prediction[0][2]), 2),
            "input": {
                "co2": co2,
                "no2": no2,
                "so2": so2,
                "pm25": pm25
            }
        }
        
        return jsonify(result)
        
    except ValueError as e:
        return jsonify({"error": f"Invalid input values: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500

if __name__ == '__main__':
    # Load or train model on startup
    load_or_train_model()
    
    # Run the Flask app
    print("\n" + "="*50)
    print("🌍 Air Quality Prediction API Server")
    print("="*50)
    print("Server running on: http://localhost:5000")
    print("API Endpoints:")
    print("  - GET  /health  - Health check")
    print("  - POST /predict - Get AQI predictions")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
