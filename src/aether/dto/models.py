from datetime import datetime
from pydantic import BaseModel, Field


class IngestRequest(BaseModel):
    sensor_id: str = Field(..., min_length=1)
    readings: dict[str, float]


class IngestResponse(BaseModel):
    status: str
    message: str
    sensor_id: str
    timestamp: datetime


class StatusResponse(BaseModel):
    status: str
    uptime_seconds: float
    active_sensors: int
    total_readings: int
    last_update: datetime | None


class ErrorResponse(BaseModel):
    detail: str
