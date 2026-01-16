// API Configuration
const API_URL = 'http://localhost:5000';

// Chart instance
let aqiChart = null;
let predictionHistory = [];

// DOM Elements
const form = document.getElementById('predictionForm');
const resultsContainer = document.getElementById('resultsContainer');
const loadingState = document.getElementById('loadingState');
const errorState = document.getElementById('errorState');
const errorMessage = document.getElementById('errorMessage');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeChart();
    loadHistoryFromStorage();
    
    // Smooth scroll for navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
});

// Form submission
form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        co2: parseFloat(document.getElementById('co2').value),
        no2: parseFloat(document.getElementById('no2').value),
        so2: parseFloat(document.getElementById('so2').value),
        pm25: parseFloat(document.getElementById('pm25').value)
    };
    
    await getPrediction(formData);
});

// Get prediction from API
async function getPrediction(data) {
    // Show loading state
    resultsContainer.style.display = 'none';
    errorState.style.display = 'none';
    loadingState.style.display = 'block';
    
    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            throw new Error('Prediction failed');
        }
        
        const result = await response.json();
        displayResults(result, data);
        
        // Add to history
        addToHistory(result, data);
        
    } catch (error) {
        console.error('Error:', error);
        showError('Failed to get prediction. Make sure the backend server is running.');
    }
}

// Display prediction results
function displayResults(prediction, inputData) {
    loadingState.style.display = 'none';
    errorState.style.display = 'none';
    resultsContainer.style.display = 'block';
    
    const { aqi_co, aqi_no2, aqi_so2 } = prediction;
    
    resultsContainer.innerHTML = `
        <div class="aqi-results">
            ${createAQICard('CO (Carbon Monoxide)', aqi_co, inputData.co2)}
            ${createAQICard('NO₂ (Nitrogen Dioxide)', aqi_no2, inputData.no2)}
            ${createAQICard('SO₂ (Sulfur Dioxide)', aqi_so2, inputData.so2)}
        </div>
    `;
    
    // Animate the results
    setTimeout(() => {
        document.querySelectorAll('.aqi-card').forEach((card, index) => {
            card.style.animation = `fadeInUp 0.5s ease ${index * 0.1}s backwards`;
        });
    }, 10);
}

// Create AQI card HTML
function createAQICard(pollutant, value, concentration) {
    const category = getAQICategory(value);
    const percentage = Math.min((value / 200) * 100, 100);
    
    return `
        <div class="aqi-card">
            <div class="aqi-header">
                <span class="aqi-label">${pollutant}</span>
                <span class="aqi-badge ${category.class}">${category.label}</span>
            </div>
            <div class="aqi-value">${value.toFixed(2)}</div>
            <div class="aqi-bar">
                <div class="aqi-bar-fill" style="width: ${percentage}%; background: ${category.color};"></div>
            </div>
            <p style="font-size: 0.75rem; color: var(--text-tertiary); margin-top: 0.5rem;">
                Concentration: ${concentration} ppm
            </p>
        </div>
    `;
}

// Get AQI category
function getAQICategory(value) {
    if (value <= 50) {
        return { label: 'Good', class: 'good', color: 'var(--success)' };
    } else if (value <= 100) {
        return { label: 'Moderate', class: 'moderate', color: 'var(--warning)' };
    } else {
        return { label: 'Unhealthy', class: 'unhealthy', color: 'var(--error)' };
    }
}

// Show error
function showError(message) {
    loadingState.style.display = 'none';
    resultsContainer.style.display = 'none';
    errorState.style.display = 'block';
    errorMessage.textContent = message;
}

// Initialize Chart
function initializeChart() {
    const ctx = document.getElementById('aqiChart').getContext('2d');
    
    aqiChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [
                {
                    label: 'CO AQI',
                    data: [],
                    borderColor: '#00d4ff',
                    backgroundColor: 'rgba(0, 212, 255, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'NO₂ AQI',
                    data: [],
                    borderColor: '#7b2ff7',
                    backgroundColor: 'rgba(123, 47, 247, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'SO₂ AQI',
                    data: [],
                    borderColor: '#ff006e',
                    backgroundColor: 'rgba(255, 0, 110, 0.1)',
                    tension: 0.4,
                    fill: true
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                    labels: {
                        color: '#a0a0b8',
                        font: {
                            family: 'Inter',
                            size: 12
                        },
                        padding: 20,
                        usePointStyle: true
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(18, 18, 26, 0.95)',
                    titleColor: '#ffffff',
                    bodyColor: '#a0a0b8',
                    borderColor: 'rgba(255, 255, 255, 0.1)',
                    borderWidth: 1,
                    padding: 12,
                    displayColors: true,
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: ${context.parsed.y.toFixed(2)}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.05)',
                        drawBorder: false
                    },
                    ticks: {
                        color: '#6b6b8a',
                        font: {
                            family: 'Inter',
                            size: 11
                        }
                    }
                },
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(255, 255, 255, 0.05)',
                        drawBorder: false
                    },
                    ticks: {
                        color: '#6b6b8a',
                        font: {
                            family: 'Inter',
                            size: 11
                        }
                    }
                }
            },
            interaction: {
                intersect: false,
                mode: 'index'
            }
        }
    });
}

// Add to history
function addToHistory(prediction, inputData) {
    const timestamp = new Date().toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit' 
    });
    
    predictionHistory.push({
        timestamp,
        co: prediction.aqi_co,
        no2: prediction.aqi_no2,
        so2: prediction.aqi_so2,
        input: inputData
    });
    
    // Keep only last 10 predictions
    if (predictionHistory.length > 10) {
        predictionHistory.shift();
    }
    
    updateChart();
    saveHistoryToStorage();
}

// Update chart
function updateChart() {
    const labels = predictionHistory.map(p => p.timestamp);
    const coData = predictionHistory.map(p => p.co);
    const no2Data = predictionHistory.map(p => p.no2);
    const so2Data = predictionHistory.map(p => p.so2);
    
    aqiChart.data.labels = labels;
    aqiChart.data.datasets[0].data = coData;
    aqiChart.data.datasets[1].data = no2Data;
    aqiChart.data.datasets[2].data = so2Data;
    
    aqiChart.update('active');
}

// Local storage
function saveHistoryToStorage() {
    localStorage.setItem('aqiHistory', JSON.stringify(predictionHistory));
}

function loadHistoryFromStorage() {
    const stored = localStorage.getItem('aqiHistory');
    if (stored) {
        predictionHistory = JSON.parse(stored);
        updateChart();
    }
}

// Add some sample data for demo purposes if no history exists
if (predictionHistory.length === 0) {
    const sampleData = [
        { timestamp: '10:00', co: 59.26, no2: 78.49, so2: 94.28 },
        { timestamp: '10:15', co: 62.15, no2: 75.32, so2: 89.45 },
        { timestamp: '10:30', co: 55.87, no2: 82.16, so2: 91.73 }
    ];
    
    predictionHistory = sampleData;
    updateChart();
}
