import json
import logging
import re
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)

WKT_POINT_PATTERN = re.compile(
    r"POINT\s*\(\s*(?P<lon>-?\d+\.?\d*)\s+(?P<lat>-?\d+\.?\d*)\s*\)",
    re.IGNORECASE,
)


def load_json(path: str) -> dict[str, Any]:
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_wkt_point(wkt: str) -> tuple[float, float] | None:
    match = WKT_POINT_PATTERN.match(wkt)
    if not match:
        return None

    lon = float(match.group("lon"))
    lat = float(match.group("lat"))

    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        return None

    return lat, lon


def load_sensors(path: str) -> dict[str, dict]:
    raw_sensors = load_json(path)
    sensors: dict[str, dict] = {}

    for entry in raw_sensors:
        coords = parse_wkt_point(entry.get("location", ""))
        if coords is None:
            logger.warning("Invalid WKT for sensor %s", entry.get("id"))
            continue

        lat, lon = coords
        sensors[entry["id"]] = {
            "id": entry["id"],
            "latitude": lat,
            "longitude": lon,
            "location": entry["location"],
            "metadata": entry.get("metadata", {}),
        }

    logger.info("Loaded %d valid sensors", len(sensors))
    return sensors
