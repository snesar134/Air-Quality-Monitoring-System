from datetime import datetime
from typing import Any

import pandas as pd

from aether.domain.sensor import SensorInfo, SensorReading
from aether.infrastructure.persistence import JsonStorage, HistoricalCsvLoader
from aether.services.datacleaning import DataCleaner


class UnauthorizedSensorError(Exception):
    pass


class InvalidReadingError(Exception):
    pass


class SensorManager:
    def __init__(
        self,
        sensors: dict[str, dict],
        storage_file: str,
        historical_csv: str,
    ):
        self.sensors: dict[str, SensorInfo] = {
            sensor_id: SensorInfo(
                sensor_id=sensor_id,
                latitude=data["latitude"],
                longitude=data["longitude"],
                location=data["location"],
                metadata=data["metadata"],
            )
            for sensor_id, data in sensors.items()
        }

        self.storage = JsonStorage(storage_file)
        self.historical_loader = HistoricalCsvLoader(historical_csv)
        self.historical_df = self.historical_loader.load_clean()

        self.start_time = datetime.utcnow()
        self.total_readings = 0

    def ingest(self, sensor_id: str, readings: dict[str, Any]) -> SensorReading:
        if sensor_id not in self.sensors:
            raise UnauthorizedSensorError(f"Sensor '{sensor_id}' is not authorized")

        valid, errors = DataCleaner.validate_readings(readings)
        if not valid:
            raise InvalidReadingError(", ".join(errors))

        reading = SensorReading(
            sensor_id=sensor_id,
            readings=readings,
            timestamp=datetime.utcnow(),
        )

        self.storage.append(reading)
        self.sensors[sensor_id].update_state(reading)

        self.total_readings += 1
        return reading

    def get_status(self) -> dict[str, Any]:
        active = sum(1 for s in self.sensors.values() if s.last_update is not None)
        last_update = max(
            (s.last_update for s in self.sensors.values() if s.last_update),
            default=None,
        )

        return {
            "status": "healthy",
            "uptime_seconds": (datetime.utcnow() - self.start_time).total_seconds(),
            "active_sensors": active,
            "total_readings": self.total_readings,
            "last_update": last_update,
        }

    def get_latest_sensor_data(self) -> list[dict[str, Any]]:
        data = []
        for sensor in self.sensors.values():
            data.append(
                {
                    "id": sensor.id,
                    "lat": sensor.latitude,
                    "lon": sensor.longitude,
                    "reading": sensor.last_reading,
                }
            )
        return data

    def get_historical_sensor_data(self, sensor_id: str) -> pd.DataFrame:
        if sensor_id not in self.sensors:
            raise KeyError(f"Sensor '{sensor_id}' does not exist")

        df = self.historical_df
        df = df[df["sensor_id"] == sensor_id]

        if df.empty:
            raise KeyError("No historical data for sensor")

        return df.copy()
