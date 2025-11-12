# Weather MCP Server

A Flask-based weather application that allows users to look up weather information by location.

## Features

- **Weather Alerts**: Get active weather alerts for any US state (by 2-letter state code)
- **Weather Forecast**: Get detailed 5-day weather forecast for any location (by latitude/longitude)
- User-friendly web interface with tabs for different lookup types
- Uses the National Weather Service (NWS) API

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

Or if using uv:
```bash
uv pip install -r requirements.txt
```

## Running the Flask App

Start the Flask web application:

```bash
python flask_app.py
```

The application will be available at `http://localhost:5000`

## Usage

### Weather Alerts
1. Go to the "Weather Alerts" tab
2. Enter a 2-letter US state code (e.g., CA, NY, TX)
3. Click "Get Weather Alerts"

### Weather Forecast
1. Go to the "Weather Forecast" tab
2. Enter latitude and longitude coordinates
3. Click "Get Weather Forecast"

Example coordinates:
- Washington DC: 38.8977, -77.0365
- New York City: 40.7128, -74.0060
- Los Angeles: 34.0522, -118.2437

## API Endpoints

- `GET /api/alerts/<state>` - Get weather alerts for a US state
- `POST /api/forecast` - Get weather forecast for coordinates (requires JSON body with `latitude` and `longitude`)

## MCP Server

The project also includes an MCP server implementation in `weather/weather.py` that can be used with MCP-compatible tools.
