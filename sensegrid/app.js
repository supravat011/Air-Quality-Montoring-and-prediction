// API Configuration
const API_URL = 'http://localhost:5001/api';
let authToken = localStorage.getItem('authToken');

// Mock Data (fallback if backend is not running)
const MOCK_OBSERVATIONS = [
    {
        id: 1,
        type: 'air_quality',
        lat: 28.6139,  // New Delhi
        lng: 77.2090,
        value: 152,
        label: 'Unhealthy',
        desc: 'PM2.5 levels elevated',
        timestamp: '10 mins ago'
    },
    {
        id: 2,
        type: 'air_quality',
        lat: 19.0760,  // Mumbai
        lng: 72.8777,
        value: 85,
        label: 'Moderate',
        desc: 'Air quality acceptable',
        timestamp: '25 mins ago'
    },
    {
        id: 3,
        type: 'noise',
        lat: 12.9716,  // Bangalore
        lng: 77.5946,
        value: 75,
        label: 'Normal',
        desc: 'Traffic noise moderate',
        timestamp: '1 hour ago'
    },
    {
        id: 4,
        type: 'temperature',
        lat: 22.5726,  // Kolkata
        lng: 88.3639,
        value: 28,
        label: 'Normal',
        desc: 'Temperature normal',
        timestamp: '2 hours ago'
    }
];

// API Helper Functions
async function apiCall(endpoint, options = {}) {
    try {
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };

        if (authToken && !options.skipAuth) {
            headers['Authorization'] = `Bearer ${authToken}`;
        }

        const response = await fetch(`${API_URL}${endpoint}`, {
            ...options,
            headers
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Authentication Functions
async function login(email, password) {
    const data = await apiCall('/auth/login', {
        method: 'POST',
        body: JSON.stringify({ email, password })
    });

    authToken = data.access_token;
    localStorage.setItem('authToken', authToken);
    localStorage.setItem('user', JSON.stringify(data.user));

    return data;
}

async function register(username, email, password) {
    const data = await apiCall('/auth/register', {
        method: 'POST',
        body: JSON.stringify({ username, email, password })
    });

    authToken = data.access_token;
    localStorage.setItem('authToken', authToken);
    localStorage.setItem('user', JSON.stringify(data.user));

    return data;
}

function logout() {
    authToken = null;
    localStorage.removeItem('authToken');
    localStorage.removeItem('user');
    window.location.href = 'index.html';
}

// Observation Functions
async function getObservations(type = null) {
    try {
        const endpoint = type ? `/observations?type=${type}` : '/observations';
        const data = await apiCall(endpoint, { skipAuth: true });
        return data.observations;
    } catch (error) {
        console.warn('Using mock data - backend not available');
        return MOCK_OBSERVATIONS;
    }
}

async function createObservation(observationData) {
    return await apiCall('/observations', {
        method: 'POST',
        body: JSON.stringify(observationData)
    });
}

// Map Initialization
let map;
let markers = [];

function initMap() {
    // Initialize map centered on India (New Delhi)
    map = L.map('map').setView([20.5937, 78.9629], 5);  // India center coordinates

    // Add light mode tile layer for better visibility
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
        maxZoom: 19
    }).addTo(map);

    // Load and display observations
    loadObservations();
}

async function loadObservations() {
    try {
        const observations = await getObservations();
        addMarkers(observations);
    } catch (error) {
        console.error('Failed to load observations:', error);
        addMarkers(MOCK_OBSERVATIONS);
    }
}

function addMarkers(observations) {
    // Clear existing markers
    markers.forEach(marker => map.removeLayer(marker));
    markers = [];

    observations.forEach(obs => {
        const color = getMarkerColor(obs.type, obs.value);

        const customIcon = L.divIcon({
            className: 'custom-marker',
            html: `<div style="
                width: 12px;
                height: 12px;
                background-color: ${color};
                border-radius: 50%;
                border: 2px solid white;
                box-shadow: 0 0 10px ${color};
            "></div>`,
            iconSize: [12, 12],
            iconAnchor: [6, 6]
        });

        const marker = L.marker([obs.lat || obs.latitude, obs.lng || obs.longitude], { icon: customIcon })
            .bindPopup(`
                <div style="min-width: 200px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                        <span style="font-weight: 600; text-transform: uppercase; font-size: 0.75rem; color: #64748b;">${obs.type || obs.observation_type}</span>
                        <span style="padding: 2px 8px; border-radius: 99px; background: ${color}20; color: ${color}; font-size: 0.75rem; font-weight: 600;">${obs.label || 'Data'}</span>
                    </div>
                    <h4 style="margin: 0 0 4px 0;">Value: ${obs.value}</h4>
                    <p style="margin: 0 0 8px 0; font-size: 0.875rem; color: #475569;">${obs.desc || obs.description || 'Environmental observation'}</p>
                    <div style="font-size: 0.75rem; color: #94a3b8;">${obs.timestamp || 'Recent'}</div>
                </div>
            `);

        marker.addTo(map);
        markers.push(marker);
    });
}

function getMarkerColor(type, value) {
    if (type === 'air_quality' || type === 'aqi') {
        if (value <= 50) return '#34d399'; // Green
        if (value <= 100) return '#fbbf24'; // Yellow
        return '#f87171'; // Red
    }
    if (type === 'noise') {
        return value > 85 ? '#f87171' : '#34d399';
    }
    return '#38bdf8'; // Blue for others
}

function filterMap(type) {
    // Update active button state
    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');

    // Filter markers
    if (type === 'all') {
        loadObservations();
    } else {
        getObservations(type).then(observations => {
            addMarkers(observations);
        });
    }
}

// Chart Initialization
function initCharts() {
    // Trend Chart
    const trendCtx = document.getElementById('trendChart')?.getContext('2d');
    if (trendCtx) {
        new Chart(trendCtx, {
            type: 'line',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                datasets: [{
                    label: 'Avg AQI',
                    data: [45, 52, 49, 60, 85, 92, 75],
                    borderColor: '#38bdf8',
                    backgroundColor: 'rgba(56, 189, 248, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: '#94a3b8' }
                    }
                },
                scales: {
                    y: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        ticks: { color: '#94a3b8' }
                    },
                    x: {
                        grid: { color: 'rgba(255, 255, 255, 0.05)' },
                        ticks: { color: '#94a3b8' }
                    }
                }
            }
        });
    }

    // Distribution Chart
    const distCtx = document.getElementById('distributionChart')?.getContext('2d');
    if (distCtx) {
        new Chart(distCtx, {
            type: 'doughnut',
            data: {
                labels: ['Good', 'Moderate', 'Unhealthy'],
                datasets: [{
                    data: [65, 25, 10],
                    backgroundColor: ['#34d399', '#fbbf24', '#f87171'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'right',
                        labels: { color: '#94a3b8' }
                    }
                }
            }
        });
    }
}

// Submission Form
function showSubmissionForm() {
    // Redirect to dashboard to use the submission modal
    window.location.href = 'dashboard.html';
    // After redirect, the dashboard will auto-open the modal
    setTimeout(() => {
        if (typeof openSubmissionModal === 'function') {
            openSubmissionModal();
        }
    }, 100);
}
