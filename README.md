# 🌍 Project Aether – Air Quality Monitoring System

Project Aether is an enterprise-grade backend for monitoring air quality in the Netherlands. It ingests real-time sensor data, processes historical records, and visualizes pollution levels (PM2.5, PM10, NO2, O3) using interactive maps and charts.

## 🚀 Features

* **Real-time Map Visualization**: Interactive map of the Netherlands showing live sensor status and pollution levels (Safe, Moderate, Unhealthy).
* **Historical Analysis**: Time-series charts for analyzing trends per sensor over time.
* **Distribution Analysis**: Monthly pollution distribution charts to identify frequency of dangerous levels.
* **Data Ingestion API**: REST endpoints to receive and validate new sensor readings.
* **Clean Architecture**: Separation of Domain, Infrastructure, and Service layers for scalability.

## 🛠️ Tech Stack

* **Framework**: FastAPI (Python)
* **Data Processing**: Pandas
* **Visualization**: Plotly & Mapbox (OpenStreetMap)
* **Server**: Uvicorn
* **Validation**: Pydantic

## 📂 Project Structure

```text
H:\vrv\
├── config/                 # Configuration files
│   ├── server_config.json  # Application settings & thresholds
│   └── sensors.json        # Metadata for registered sensors
├── src/
│   └── aether/
│       ├── domain/         # Pure data models (SensorInfo, Reading)
│       ├── dto/            # Data Transfer Objects (Pydantic models)
│       ├── infrastructure/ # File I/O & Persistence
│       ├── services/       # Business logic (Map, History, Cleaning)
│       └── main.py         # FastAPI application entry point
├── data/                   # Storage for live ingested JSON readings
├── historical_readings.csv # Historical dataset (source of truth)
└── README.md

## Create virtual environment (Windows)
python -m venv venv
.\venv\Scripts\Activate.ps1

## Install dependencies
pip install -r requirements.txt

## Important: You must run the server from the src directory for the module imports to work correctly
cd src
uvicorn aether.main:app -- port 8001--reload

Dashboard: http://127.0.0.1:8001

Interactive API Docs: http://127.0.0.1:8001/docs


## API Endpoints
Method	      Endpoint	                           Description
GET	             /	                               Dashboard Home: Links to map and status pages.
GET	             /map	                           Live Map: Renders an HTML page with the Plotly sensor map.
GET	        /history/{sensor_id}	               History Chart: Interactive line chart for a specific sensor.
GET	    /distribution/{year}/{month}               Analysis: Bar chart showing pollution severity distribution.
GET	          /status	                           Health Check: Uptime, active sensor count, and total readings.
POST	      /ingest	                           Ingest Data: Submit new readings (Requires JSON payload).