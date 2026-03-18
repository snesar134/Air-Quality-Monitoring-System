import json
from pathlib import Path
from typing import Any

import pandas as pd

from aether.domain.sensor import SensorReading


class JsonStorage:
    def __init__(self, file_path: str):
        self.path = Path(file_path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def load(self) -> list[dict[str, Any]]:
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def append(self, reading: SensorReading) -> None:
        data = self.load()
        data.append(reading.to_dict())
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


class HistoricalCsvLoader:
    def __init__(self, csv_path: str):
        self.csv_path = csv_path

    def load_clean(self) -> pd.DataFrame:
        df = pd.read_csv(self.csv_path)

        df = df.dropna(subset=["sensor_id", "timestamp"])
        df = df[df["pm25"] >= 0]
        df = df[df["pm25"] <= 500]

        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.dropna(subset=["timestamp"])

        return df
