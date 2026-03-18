from datetime import datetime
from typing import Any


class SensorReading:
    def __init__(self, sensor_id: str, readings: dict[str, Any], timestamp: datetime):
        self.sensor_id = sensor_id
        self.readings = readings
        self.timestamp = timestamp

    def to_dict(self) -> dict[str, Any]:
        return {
            "sensor_id": self.sensor_id,
            "readings": self.readings,
            "timestamp": self.timestamp.isoformat(),
        }


class SensorInfo:
    def __init__(
        self,
        sensor_id: str,
        latitude: float,
        longitude: float,
        location: str,
        metadata: dict[str, Any],
    ):
        self.id = sensor_id
        self.latitude = latitude
        self.longitude = longitude
        self.location = location
        self.metadata = metadata

        self.last_reading: dict[str, Any] | None = None
        self.last_update: datetime | None = None

    def update_state(self, reading: SensorReading) -> None:
        self.last_reading = reading.readings
        self.last_update = reading.timestamp
