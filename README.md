# 🌍 Air Quality Prediction & Monitoring Platform

A comprehensive air quality monitoring and prediction system featuring both a simple prediction API and a full-stack crowdsourced environmental monitoring platform (SenseGrid).

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Projects](#projects)
  - [1. Simple AQI Prediction Tool](#1-simple-aqi-prediction-tool-website)
  - [2. SenseGrid Platform](#2-sensegrid-platform-sensegrid)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Machine Learning Model](#machine-learning-model)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## 🎯 Overview

This repository contains two complementary air quality solutions:

1. **Simple AQI Prediction Tool** - A lightweight web application for quick Air Quality Index predictions
2. **SenseGrid Platform** - A full-stack crowdsourced environmental monitoring system with real-time data visualization, user authentication, and AI-powered anomaly detection

Both projects leverage machine learning to analyze environmental data and provide actionable insights for monitoring and improving air quality.

---

## 📦 Projects

### 1. Simple AQI Prediction Tool (`/website`)

A modern, user-friendly web application for instant AQI predictions based on pollutant concentrations.

#### Features
- ✨ **Real-time Predictions** - Instant AQI calculations for CO, NO₂, and SO₂
- 🎨 **Beautiful UI** - Modern dark theme with glassmorphic design
- 📊 **Interactive Charts** - Visualize prediction history with Chart.js
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile
- 🤖 **ML-Powered** - Random Forest algorithm trained on environmental data

#### Quick Start

```bash
# Navigate to website directory
cd website

# Install dependencies
pip install flask flask-cors pandas numpy scikit-learn

# Start the server
python app.py
```

Then open `website/index.html` in your browser.

**API Endpoint**: `http://localhost:5000`

#### Example Usage

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "co2": 650,
    "no2": 0.07,
    "so2": 0.1,
    "pm25": 0.03
  }'
```

**Response:**
```json
{
  "aqi_co": 59.26,
  "aqi_no2": 78.49,
  "aqi_so2": 94.28,
  "input": {
    "co2": 650,
    "no2": 0.07,
    "so2": 0.1,
    "pm25": 0.03
  }
}
```

📖 **[Full Documentation](website/README.md)**

---

### 2. SenseGrid Platform (`/sensegrid`)

A comprehensive full-stack platform for crowdsourced environmental monitoring with advanced features.

#### Features
- 🔐 **User Authentication** - Secure JWT-based login/registration system
- 🗺️ **Interactive Map** - Real-time observation markers with Leaflet.js
- 📊 **Analytics Dashboard** - Comprehensive data visualization with Chart.js
- 🤖 **AI Predictions** - Automated AQI predictions for all observations
- 🚨 **Anomaly Detection** - Automatic alerts for unusual environmental readings
- 📸 **Image Upload** - Attach photos to observations
- 📧 **Email Notifications** - Alerts for critical air quality events
- 📈 **Data Export** - Export observations and analytics
- 🎯 **Admin Panel** - User management and system monitoring

#### Quick Start

```bash
# Navigate to sensegrid directory
cd sensegrid

# Install backend dependencies
cd backend
pip install -r requirements.txt

# Start the backend server
python app.py
```

In a new terminal:
```bash
# Navigate to sensegrid directory
cd sensegrid

# Start a simple HTTP server for frontend
python -m http.server 8000
```

**Frontend**: `http://localhost:8000`  
**Backend API**: `http://localhost:5001`

#### User Flow

1. **Register/Login** - Create an account at `auth.html`
2. **Dashboard** - View your stats and recent activity
3. **Submit Observations** - Add environmental data with location
4. **View Map** - See all observations on an interactive map
5. **Analytics** - Explore trends, charts, and anomalies
6. **Admin Panel** - Manage users and system settings (admin only)

📖 **[Full Documentation](sensegrid/README.md)**

---

## 🌟 Key Features

### Machine Learning & AI
- **Random Forest Regression** for AQI prediction
- **Anomaly Detection** using statistical methods
- **Multi-pollutant Analysis** (CO, NO₂, SO₂, PM2.5)
- **Real-time Predictions** on user submissions

### Data Visualization
- **Interactive Charts** - Line, bar, and doughnut charts
- **Heat Maps** - Spatial distribution of air quality
- **Time Series Analysis** - Trends over time
- **Statistical Summaries** - Min, max, average calculations

### User Experience
- **Modern UI/UX** - Glassmorphic design with smooth animations
- **Responsive Layout** - Mobile-first design approach
- **Real-time Updates** - Live data without page refresh
- **Geolocation Support** - Automatic location detection

---

## 🛠️ Technology Stack

### Frontend
- **HTML5/CSS3** - Modern semantic markup and styling
- **Vanilla JavaScript** - No framework dependencies
- **Chart.js** - Data visualization
- **Leaflet.js** - Interactive maps (SenseGrid)
- **Google Fonts** - Inter typography

### Backend
- **Python 3.8+** - Core programming language
- **Flask** - Web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Flask-SQLAlchemy** - ORM for database operations
- **Flask-JWT-Extended** - Authentication (SenseGrid)

### Machine Learning
- **scikit-learn** - Random Forest models
- **pandas** - Data manipulation
- **numpy** - Numerical computations
- **pickle** - Model serialization

### Database
- **SQLite** - Lightweight relational database (SenseGrid)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Edge, Safari)
- pip (Python package manager)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Eteh1/Air-Quality-Prediction-Model.git
cd Air-Quality-Prediction-Model
```

2. **Choose your project:**

**For Simple Prediction Tool:**
```bash
cd website
pip install -r requirements.txt
python app.py
```

**For SenseGrid Platform:**
```bash
cd sensegrid/backend
pip install -r requirements.txt
python app.py
```

3. **Access the application:**
- Simple Tool: Open `website/index.html` in browser
- SenseGrid: Navigate to `http://localhost:8000`

---

## 📁 Project Structure

```
Air-Quality-Prediction-Model/
├── website/                          # Simple AQI Prediction Tool
│   ├── index.html                    # Main web interface
│   ├── styles.css                    # Styling and design system
│   ├── script.js                     # Frontend logic
│   ├── app.py                        # Flask backend API
│   ├── requirements.txt              # Python dependencies
│   ├── aqi_model.pkl                 # Trained ML model
│   └── README.md                     # Website documentation
│
├── sensegrid/                        # Full-Stack Platform
│   ├── index.html                    # Landing page
│   ├── auth.html                     # Login/Registration
│   ├── dashboard.html                # User dashboard
│   ├── map.html                      # Interactive map
│   ├── analytics.html                # Data visualization
│   ├── admin.html                    # Admin panel
│   ├── styles.css                    # Design system
│   ├── dashboard.css                 # Dashboard styles
│   ├── app.js                        # Frontend logic
│   ├── location-helper.js            # Geolocation utilities
│   ├── backend/                      # Backend application
│   │   ├── app.py                    # Flask server
│   │   ├── models.py                 # Database models
│   │   ├── requirements.txt          # Dependencies
│   │   ├── aqi_model.pkl             # ML model
│   │   ├── instance/                 # Database files
│   │   └── uploads/                  # User-uploaded images
│   └── README.md                     # SenseGrid documentation
│
├── air_quality_dataset_*.csv         # Training datasets
├── Code                              # Legacy prediction scripts
├── Code2                             # Additional scripts
├── Air Quality Prediction.py         # Standalone prediction script
├── License.txt                       # MIT License
└── README.md                         # This file
```

---

## 📡 API Documentation

### Simple Prediction Tool API

#### Base URL
```
http://localhost:5000
```

#### Endpoints

**1. Health Check**
```http
GET /health
```
Response:
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

**2. Predict AQI**
```http
POST /predict
Content-Type: application/json

{
  "co2": 650,      // 400-1000 ppm
  "no2": 0.07,     // 0.01-0.2 ppm
  "so2": 0.1,      // 0.01-0.5 ppm
  "pm25": 0.03     // 0.01-0.05 mg/m³
}
```

### SenseGrid Platform API

#### Base URL
```
http://localhost:5001/api
```

#### Authentication Endpoints

**1. Register**
```http
POST /auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123"
}
```

**2. Login**
```http
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepass123"
}
```

**3. Get Profile**
```http
GET /auth/profile
Authorization: Bearer <token>
```

#### Observation Endpoints

**1. Submit Observation**
```http
POST /observations
Authorization: Bearer <token>
Content-Type: application/json

{
  "type": "air_quality",
  "value": 75.5,
  "latitude": 40.7128,
  "longitude": -74.0060,
  "location_name": "New York City",
  "description": "High pollution near highway"
}
```

**2. Get All Observations**
```http
GET /observations
```

**3. Get Observation by ID**
```http
GET /observations/:id
```

#### Analytics Endpoints

**1. Get All Predictions**
```http
GET /predictions
```

**2. Get Anomalies**
```http
GET /predictions/anomalies
```

**3. Get Statistics**
```http
GET /analytics/statistics
```

---

## 🤖 Machine Learning Model

### Algorithm
**Random Forest Regressor** with 100 estimators

### Features
- Month (temporal component)
- CO₂ concentration (ppm)
- NO₂ concentration (ppm)
- SO₂ concentration (ppm)
- PM2.5 concentration (mg/m³)

### Targets
- AQI for Carbon Monoxide (CO)
- AQI for Nitrogen Dioxide (NO₂)
- AQI for Sulfur Dioxide (SO₂)

### Training Data
The model is trained on synthetic environmental data that simulates real-world air quality patterns. For production use, replace with actual historical air quality datasets.

### Model Performance
- **Accuracy**: Optimized for demonstration purposes
- **Inference Time**: < 100ms per prediction
- **Model Size**: ~76KB (serialized)

### AQI Categories

| Range | Category | Description |
|-------|----------|-------------|
| 0-50 | Good | Air quality is satisfactory |
| 51-100 | Moderate | Acceptable air quality |
| 101-150 | Unhealthy for Sensitive Groups | May cause issues for sensitive individuals |
| 151-200 | Unhealthy | Everyone may experience health effects |
| 201-300 | Very Unhealthy | Health alert |
| 301+ | Hazardous | Emergency conditions |

---

## 🎨 Design Philosophy

### Visual Design
- **Dark Theme** - Reduces eye strain, modern aesthetic
- **Glassmorphism** - Frosted glass effect with backdrop blur
- **Vibrant Gradients** - Eye-catching color schemes
- **Smooth Animations** - Micro-interactions for better UX

### Color Palette
```css
Primary: #667eea → #764ba2 (Purple gradient)
Success: #10b981 (Green)
Warning: #f59e0b (Amber)
Danger: #ef4444 (Red)
Background: #0f172a (Dark slate)
Surface: rgba(255, 255, 255, 0.05) (Glass)
```

### Typography
- **Font Family**: Inter (Google Fonts)
- **Weights**: 300 (Light), 400 (Regular), 600 (Semibold), 700 (Bold)

---

## 🧪 Testing

### Manual Testing Checklist

**Simple Prediction Tool:**
- [ ] Server starts without errors
- [ ] Frontend loads correctly
- [ ] Input validation works
- [ ] Predictions return valid results
- [ ] Charts update with new data
- [ ] Responsive design on mobile

**SenseGrid Platform:**
- [ ] User registration works
- [ ] Login authentication succeeds
- [ ] Dashboard displays user stats
- [ ] Map shows observation markers
- [ ] Observations can be submitted
- [ ] Analytics charts render
- [ ] Admin panel accessible (admin users)
- [ ] Image upload functionality
- [ ] Anomaly detection triggers

### Sample Test Data

**Good Air Quality:**
```json
{
  "co2": 450,
  "no2": 0.02,
  "so2": 0.02,
  "pm25": 0.015
}
```

**Moderate Air Quality:**
```json
{
  "co2": 650,
  "no2": 0.07,
  "so2": 0.1,
  "pm25": 0.03
}
```

**Unhealthy Air Quality:**
```json
{
  "co2": 900,
  "no2": 0.15,
  "so2": 0.4,
  "pm25": 0.045
}
```

---

## 🔧 Troubleshooting

### Common Issues

**Issue: Port already in use**
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (Windows)
taskkill /PID <process_id> /F

# Or use a different port
python app.py --port 5001
```

**Issue: Module not found**
```bash
# Ensure you're in the correct directory
cd website  # or sensegrid/backend

# Reinstall dependencies
pip install -r requirements.txt
```

**Issue: CORS errors**
- Ensure Flask-CORS is installed
- Check that backend is running
- Verify API URL in frontend code

**Issue: Database errors (SenseGrid)**
```bash
# Delete and recreate database
cd sensegrid/backend
rm -rf instance/
python app.py  # Will recreate database
```

**Issue: Model not loading**
```bash
# Delete existing model to retrain
rm aqi_model.pkl
python app.py  # Will train new model
```

---

## 📈 Future Enhancements

### Planned Features
- [ ] Real-time sensor integration (IoT devices)
- [ ] Mobile applications (iOS/Android)
- [ ] Advanced ML models (LSTM, XGBoost)
- [ ] Weather API integration
- [ ] Multi-language support
- [ ] Data export to CSV/PDF
- [ ] Email notification system
- [ ] Social sharing features
- [ ] Historical data comparison
- [ ] Air quality forecasting

### Scalability Improvements
- [ ] PostgreSQL/MySQL database migration
- [ ] Redis caching layer
- [ ] Docker containerization
- [ ] Kubernetes deployment
- [ ] Load balancing
- [ ] CDN integration

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### How to Contribute

1. **Fork the repository**
```bash
git clone https://github.com/YOUR_USERNAME/Air-Quality-Prediction-Model.git
```

2. **Create a feature branch**
```bash
git checkout -b feature/amazing-feature
```

3. **Make your changes**
- Follow existing code style
- Add comments for complex logic
- Update documentation as needed

4. **Test your changes**
- Ensure all features work
- Test on multiple browsers
- Verify API endpoints

5. **Commit your changes**
```bash
git commit -m "Add amazing feature"
```

6. **Push to your fork**
```bash
git push origin feature/amazing-feature
```

7. **Open a Pull Request**
- Describe your changes clearly
- Reference any related issues
- Include screenshots if applicable

### Code Style Guidelines
- **Python**: Follow PEP 8
- **JavaScript**: Use ES6+ features
- **HTML/CSS**: Semantic markup, BEM naming
- **Comments**: Explain why, not what

### Reporting Bugs
- Use GitHub Issues
- Include steps to reproduce
- Provide error messages/screenshots
- Specify your environment (OS, Python version, browser)

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2024 Air Quality Prediction Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

See [License.txt](License.txt) for full details.

---

## 👥 Contact

### Project Maintainers

**Akajiaku Charles**
- Email: akajiakuflowz@gmail.com
- GitHub: [@Akajiaku11](https://github.com/Akajiaku11)

**Original Author**
- GitHub: [@Eteh1](https://github.com/Eteh1)

### Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/Eteh1/Air-Quality-Prediction-Model/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Eteh1/Air-Quality-Prediction-Model/discussions)
- 📧 **Email**: akajiakuflowz@gmail.com

---

## 🙏 Acknowledgments

### Built With
- [Flask](https://flask.palletsprojects.com/) - Python web framework
- [scikit-learn](https://scikit-learn.org/) - Machine learning library
- [Chart.js](https://www.chartjs.org/) - JavaScript charting
- [Leaflet.js](https://leafletjs.com/) - Interactive maps
- [Google Fonts](https://fonts.google.com/) - Inter typography

### Inspiration
This project was inspired by the need for accessible air quality monitoring tools and the power of crowdsourced environmental data.

### Data Sources
- Environmental Protection Agency (EPA)
- World Health Organization (WHO) Air Quality Guidelines
- OpenAQ - Open Air Quality Data

---

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/Eteh1/Air-Quality-Prediction-Model?style=social)
![GitHub forks](https://img.shields.io/github/forks/Eteh1/Air-Quality-Prediction-Model?style=social)
![GitHub issues](https://img.shields.io/github/issues/Eteh1/Air-Quality-Prediction-Model)
![GitHub pull requests](https://img.shields.io/github/issues-pr/Eteh1/Air-Quality-Prediction-Model)

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

**🌍 Together, we can monitor and improve air quality worldwide! ✨**

Made with ❤️ by the Air Quality Prediction Team

</div>
