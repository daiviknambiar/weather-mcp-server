from flask import Flask, render_template, request, jsonify
import asyncio
import httpx
from typing import Any

app = Flask(__name__)

# API Configuration
NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

# Helper functions (from weather/weather.py)
async def make_nws_request(url: str) -> dict[str, Any] | None:
    """Make a request to the NWS API with proper error handling."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/geo+json"
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error making request: {e}")
            return None

def format_alert(feature: dict) -> dict:
    """Format an alert feature into a dictionary."""
    props = feature["properties"]
    return {
        "event": props.get('event', 'Unknown'),
        "area": props.get('areaDesc', 'Unknown'),
        "severity": props.get('severity', 'Unknown'),
        "description": props.get('description', 'No description available'),
        "instructions": props.get('instruction', 'No specific instructions provided')
    }

async def get_alerts(state: str) -> dict:
    """Get weather alerts for a US state."""
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    data = await make_nws_request(url)

    if not data or "features" not in data:
        return {"error": "Unable to fetch alerts or no alerts found."}

    if not data["features"]:
        return {"message": "No active alerts for this state."}

    alerts = [format_alert(feature) for feature in data["features"]]
    return {"alerts": alerts}

async def get_forecast(latitude: float, longitude: float) -> dict:
    """Get weather forecast for a location."""
    points_url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    points_data = await make_nws_request(points_url)

    if not points_data:
        return {"error": "Unable to fetch forecast data for this location."}

    forecast_url = points_data["properties"]["forecast"]
    forecast_data = await make_nws_request(forecast_url)

    if not forecast_data:
        return {"error": "Unable to fetch detailed forecast."}

    periods = forecast_data["properties"]["periods"]
    forecasts = []
    for period in periods[:5]:
        forecast = {
            "name": period['name'],
            "temperature": period['temperature'],
            "temperatureUnit": period['temperatureUnit'],
            "windSpeed": period['windSpeed'],
            "windDirection": period['windDirection'],
            "detailedForecast": period['detailedForecast']
        }
        forecasts.append(forecast)

    return {"forecasts": forecasts}

# Routes
@app.route('/')
def index():
    """Main page with weather location input."""
    return render_template('index.html')

@app.route('/api/alerts/<state>')
def alerts(state):
    """Get weather alerts for a state."""
    result = asyncio.run(get_alerts(state.upper()))
    return jsonify(result)

@app.route('/api/forecast', methods=['POST'])
def forecast():
    """Get weather forecast for coordinates."""
    data = request.get_json()
    latitude = data.get('latitude')
    longitude = data.get('longitude')

    if latitude is None or longitude is None:
        return jsonify({"error": "Latitude and longitude are required"}), 400

    try:
        lat = float(latitude)
        lon = float(longitude)
        result = asyncio.run(get_forecast(lat, lon))
        return jsonify(result)
    except ValueError:
        return jsonify({"error": "Invalid latitude or longitude"}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
