from typing import Optional

from aether.services.sensormanager import SensorManager

_sensor_manager: Optional[SensorManager] = None


def initialize_services(sensor_manager: SensorManager) -> None:
    global _sensor_manager
    _sensor_manager = sensor_manager


def get_sensor_manager() -> SensorManager:
    if _sensor_manager is None:
        raise RuntimeError("SensorManager not initialized")
    return _sensor_manager
