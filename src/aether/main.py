from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from contextlib import asynccontextmanager

from aether.dependencies import initialize_services, get_sensor_manager
from aether.infrastructure.config_loader import load_json, load_sensors
from aether.services.sensormanager import (
    SensorManager,
    UnauthorizedSensorError,
    InvalidReadingError,
)
from aether.services.mapvisualization import MapVisualizer
from aether.services.temporalvisualization import TemporalVisualizer
from aether.dto.models import (
    IngestRequest,
    IngestResponse,
    StatusResponse,
)

CONFIG_PATH = "../config/server_config.json"
SENSORS_PATH = "../config/sensors.json"
CSV_PATH = "../historical_readings.csv"

@asynccontextmanager
async def lifespan(app: FastAPI):
    config = load_json(CONFIG_PATH)
    sensors = load_sensors(SENSORS_PATH)

    manager = SensorManager(
        sensors=sensors,
        storage_file=config["storage_file"],
        historical_csv=config["historical_data_file"],
    )

    initialize_services(manager)

    app.state.config = config
    app.state.map_viz = MapVisualizer(config["thresholds"], config["map_config"])
    app.state.temporal_viz = TemporalVisualizer()

    yield


app = FastAPI(
    title="Project Aether",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", response_class=HTMLResponse)
def welcome():
    return """
    <h1>Project Aether</h1>
    <ul>
      <li><a href="/map">Real-time Map</a></li>
      <li><a href="/status">System Status</a></li>
      <li><a href="/docs">API Docs</a></li>
    </ul>
    """

@app.post("/ingest", response_model=IngestResponse)
def ingest(
    request: IngestRequest,
    manager: SensorManager = Depends(get_sensor_manager),
):
    try:
        reading = manager.ingest(request.sensor_id, request.readings)
        return IngestResponse(
            status="success",
            message="Reading ingested",
            sensor_id=reading.sensor_id,
            timestamp=reading.timestamp,
        )
    except UnauthorizedSensorError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except InvalidReadingError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/map", response_class=HTMLResponse)
def map_view(manager: SensorManager = Depends(get_sensor_manager)):
    html = app.state.map_viz.create_map(manager.get_latest_sensor_data())
    return html


@app.get("/status", response_model=StatusResponse)
def status(manager: SensorManager = Depends(get_sensor_manager)):
    return StatusResponse(**manager.get_status())


@app.get("/history/{sensor_id}", response_class=HTMLResponse)
def history(sensor_id: str, manager: SensorManager = Depends(get_sensor_manager)):
    try:
        df = manager.get_historical_sensor_data(sensor_id)
        return app.state.temporal_viz.create_time_series(df, sensor_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Sensor or data not found")


@app.get("/distribution/{year}/{month}", response_class=HTMLResponse)
def distribution(
    year: int,
    month: int,
    manager: SensorManager = Depends(get_sensor_manager),
):
    if not 1 <= month <= 12:
        raise HTTPException(status_code=400, detail="Invalid month")

    try:
        return app.state.temporal_viz.create_distribution_chart(
            manager.historical_df,
            app.state.config["thresholds"],
            year,
            month,
        )
    except ValueError:
        raise HTTPException(status_code=404, detail="No data for given period")
