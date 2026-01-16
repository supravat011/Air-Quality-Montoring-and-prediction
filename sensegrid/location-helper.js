// Location summary display function
function displayLocationSummary(observations) {
    const locationMap = {};

    observations.forEach(obs => {
        const key = `${obs.latitude.toFixed(2)},${obs.longitude.toFixed(2)}`;
        if (!locationMap[key]) {
            locationMap[key] = {
                lat: obs.latitude,
                lng: obs.longitude,
                count: 0,
                types: new Set()
            };
        }
        locationMap[key].count++;
        locationMap[key].types.add(obs.type);
    });

    const container = document.getElementById('locationSummary');
    container.innerHTML = '';

    if (Object.keys(locationMap).length === 0) {
        container.innerHTML = '<div style="color: var(--text-tertiary);">No observations yet. Submit some data to see analytics!</div>';
        return;
    }

    Object.values(locationMap).forEach(loc => {
        const badge = document.createElement('div');
        badge.style.cssText = 'padding: 8px 16px; background: rgba(56, 189, 248, 0.1); border-radius: 8px; border: 1px solid rgba(56, 189, 248, 0.2);';
        badge.innerHTML = `
            <div style="font-weight: 600; color: var(--accent-primary);">${getCityName(loc.lat, loc.lng)}</div>
            <div style="font-size: 0.75rem; color: var(--text-secondary);">${loc.count} observations</div>
        `;
        container.appendChild(badge);
    });
}

function getCityName(lat, lng) {
    // City mapping for India
    const cities = [
        { name: 'New Delhi', lat: 28.6, lng: 77.2 },
        { name: 'Mumbai', lat: 19.0, lng: 72.8 },
        { name: 'Bangalore', lat: 12.9, lng: 77.5 },
        { name: 'Kolkata', lat: 22.5, lng: 88.3 },
        { name: 'Chennai', lat: 13.0, lng: 80.2 },
        { name: 'Hyderabad', lat: 17.3, lng: 78.4 },
        { name: 'Pune', lat: 18.5, lng: 73.8 }
    ];

    // Find closest city
    let closest = cities[0];
    let minDist = Math.abs(lat - closest.lat) + Math.abs(lng - closest.lng);

    cities.forEach(city => {
        const dist = Math.abs(lat - city.lat) + Math.abs(lng - city.lng);
        if (dist < minDist) {
            minDist = dist;
            closest = city;
        }
    });

    return minDist < 1 ? closest.name : `Location (${lat.toFixed(2)}, ${lng.toFixed(2)})`;
}

// Add this to loadAnalytics function after initializing charts:
// displayLocationSummary(observations);
