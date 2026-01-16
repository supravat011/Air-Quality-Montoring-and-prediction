from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    observations = db.relationship('Observation', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat()
        }

class Observation(db.Model):
    __tablename__ = 'observations'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    observation_type = db.Column(db.String(50), nullable=False)  # 'air_quality', 'temperature', 'noise'
    value = db.Column(db.Float, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    location_name = db.Column(db.String(200))
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))  # Path to uploaded image
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    prediction = db.relationship('Prediction', backref='observation', uselist=False, cascade='all, delete-orphan')
    
    def to_dict(self):
        result = {
            'id': self.id,
            'user_id': self.user_id,
            'type': self.observation_type,
            'value': self.value,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'location_name': self.location_name,
            'description': self.description,
            'image_url': self.image_url,
            'timestamp': self.timestamp.isoformat()
        }
        
        if self.prediction:
            result['prediction'] = self.prediction.to_dict()
        
        return result

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    observation_id = db.Column(db.Integer, db.ForeignKey('observations.id'), nullable=True)
    aqi_co = db.Column(db.Float)
    aqi_no2 = db.Column(db.Float)
    aqi_so2 = db.Column(db.Float)
    is_anomaly = db.Column(db.Boolean, default=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'observation_id': self.observation_id,
            'aqi_co': self.aqi_co,
            'aqi_no2': self.aqi_no2,
            'aqi_so2': self.aqi_so2,
            'is_anomaly': self.is_anomaly,
            'timestamp': self.timestamp.isoformat()
        }
