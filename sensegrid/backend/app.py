from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from models import db, User, Observation, Prediction
import os
from datetime import timedelta
import pandas as pd
import numpy as np
import pickle
from sklearn.ensemble import RandomForestRegressor
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sensegrid.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-in-production'  # Change this!
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Create upload folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=7)

# Initialize extensions
db.init_app(app)
jwt = JWTManager(app)

# Global ML model
ml_model = None

def load_ml_model():
    """Load or train the ML model"""
    global ml_model
    model_path = 'aqi_model.pkl'  # Store in backend directory
    
    if os.path.exists(model_path):
        print("Loading existing ML model...")
        with open(model_path, 'rb') as f:
            ml_model = pickle.load(f)
        print("ML model loaded successfully!")
    else:
        print("Training new ML model...")
        # Train model with synthetic data
        np.random.seed(42)
        months = ["January", "February", "March", "April", "May"]
        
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
        
        X = df[["Month", "CO2", "NO2", "SO2", "PM2.5"]]
        y = df[["AQI_CO", "AQI_NO2", "AQI_SO2"]]
        
        ml_model = RandomForestRegressor(n_estimators=100, random_state=0)
        ml_model.fit(X, y)
        
        # Save model
        with open(model_path, 'wb') as f:
            pickle.dump(ml_model, f)
        print("ML model trained and saved!")

# ============= AUTHENTICATION ROUTES =============

@app.route('/api/auth/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data.get('username') or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Check if user exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # Create new user
        user = User(
            username=data['username'],
            email=data['email']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        # Create access token
        access_token = create_access_token(identity=user.id)
        
        return jsonify({
            'message': 'User created successfully',
            'access_token': access_token,
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Missing email or password'}), 400
        
        user = User.query.filter_by(email=data['email']).first()
        
        if not user or not user.check_password(data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        access_token = create_access_token(identity=user.id)
        
        return jsonify({
            'access_token': access_token,
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current user profile"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= OBSERVATION ROUTES =============

@app.route('/api/observations', methods=['POST'])
@jwt_required()
def create_observation():
    """Submit a new observation"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate input
        required_fields = ['type', 'value', 'latitude', 'longitude']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Create observation
        observation = Observation(
            user_id=user_id,
            observation_type=data['type'],
            value=float(data['value']),
            latitude=float(data['latitude']),
            longitude=float(data['longitude']),
            location_name=data.get('location_name'),
            description=data.get('description')
        )
        
        db.session.add(observation)
        db.session.flush()  # Get observation ID
        
        # If air quality observation, generate prediction
        if data['type'] == 'air_quality' and ml_model:
            try:
                # Prepare input for ML model
                input_data = pd.DataFrame({
                    "Month": [5],  # Default month
                    "CO2": [data.get('co2', 650)],
                    "NO2": [data.get('no2', 0.07)],
                    "SO2": [data.get('so2', 0.1)],
                    "PM2.5": [data.get('pm25', 0.03)]
                })
                
                pred = ml_model.predict(input_data)
                
                # Check for anomalies (simple threshold-based)
                is_anomaly = any(val > 100 for val in pred[0])
                
                prediction = Prediction(
                    observation_id=observation.id,
                    aqi_co=float(pred[0][0]),
                    aqi_no2=float(pred[0][1]),
                    aqi_so2=float(pred[0][2]),
                    is_anomaly=is_anomaly
                )
                
                db.session.add(prediction)
            except Exception as e:
                print(f"Prediction error: {e}")
        
        db.session.commit()
        
        return jsonify({
            'message': 'Observation created successfully',
            'observation': observation.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.route('/api/observations', methods=['GET'])
def get_observations():
    """Get all observations with optional filters"""
    try:
        # Get query parameters
        obs_type = request.args.get('type')
        limit = request.args.get('limit', 100, type=int)
        
        query = Observation.query
        
        if obs_type:
            query = query.filter_by(observation_type=obs_type)
        
        observations = query.order_by(Observation.timestamp.desc()).limit(limit).all()
        
        return jsonify({
            'observations': [obs.to_dict() for obs in observations],
            'count': len(observations)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/observations/<int:obs_id>', methods=['GET'])
def get_observation(obs_id):
    """Get specific observation"""
    try:
        observation = Observation.query.get(obs_id)
        
        if not observation:
            return jsonify({'error': 'Observation not found'}), 404
        
        return jsonify(observation.to_dict()), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/observations/user/<int:user_id>', methods=['GET'])
def get_user_observations(user_id):
    """Get observations by user"""
    try:
        observations = Observation.query.filter_by(user_id=user_id).order_by(Observation.timestamp.desc()).all()
        
        return jsonify({
            'observations': [obs.to_dict() for obs in observations],
            'count': len(observations)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= PREDICTION ROUTES =============

@app.route('/api/predictions', methods=['GET'])
def get_predictions():
    """Get all predictions"""
    try:
        predictions = Prediction.query.order_by(Prediction.timestamp.desc()).limit(100).all()
        
        return jsonify({
            'predictions': [pred.to_dict() for pred in predictions],
            'count': len(predictions)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predictions/anomalies', methods=['GET'])
def get_anomalies():
    """Get detected anomalies"""
    try:
        anomalies = Prediction.query.filter_by(is_anomaly=True).order_by(Prediction.timestamp.desc()).limit(50).all()
        
        return jsonify({
            'anomalies': [pred.to_dict() for pred in anomalies],
            'count': len(anomalies)
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= ANALYTICS ROUTES =============

@app.route('/api/analytics/statistics', methods=['GET'])
def get_statistics():
    """Get overall statistics"""
    try:
        total_observations = Observation.query.count()
        total_users = User.query.count()
        total_predictions = Prediction.query.count()
        total_anomalies = Prediction.query.filter_by(is_anomaly=True).count()
        
        return jsonify({
            'total_observations': total_observations,
            'total_users': total_users,
            'total_predictions': total_predictions,
            'total_anomalies': total_anomalies
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= HEALTH CHECK =============

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'ml_model_loaded': ml_model is not None
    }), 200

@app.route('/', methods=['GET'])
def index():
    """API information"""
    return jsonify({
        'name': 'SenseGrid API',
        'version': '1.0',
        'endpoints': {
            'auth': {
                'POST /api/auth/register': 'Register new user',
                'POST /api/auth/login': 'Login user',
                'GET /api/auth/profile': 'Get user profile (requires JWT)'
            },
            'observations': {
                'POST /api/observations': 'Create observation (requires JWT)',
                'GET /api/observations': 'Get all observations',
                'GET /api/observations/:id': 'Get specific observation',
                'GET /api/observations/user/:userId': 'Get user observations'
            },
            'predictions': {
                'GET /api/predictions': 'Get all predictions',
                'GET /api/predictions/anomalies': 'Get anomalies'
            },
            'analytics': {
                'GET /api/analytics/statistics': 'Get statistics'
            }
        }
    }), 200

if __name__ == '__main__':
    with app.app_context():
        # Create tables
        db.create_all()
        print("Database tables created!")
        
        # Load ML model
        load_ml_model()
    
    print("\n" + "="*60)
    print("🌍 SenseGrid API Server")
    print("="*60)
    print("Server running on: http://localhost:5001")
    print("API Documentation: http://localhost:5001/")
    print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
