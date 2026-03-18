from typing import Any

import pandas as pd


class DataCleaner:
    @staticmethod
    def validate_readings(readings: dict[str, Any]) -> tuple[bool, list[str]]:
        errors: list[str] = []

        for key, value in readings.items():
            if not isinstance(value, (int, float)):
                errors.append(f"{key} must be numeric")
            elif value < 0:
                errors.append(f"{key} must be non-negative")

        return len(errors) == 0, errors

    @staticmethod
    def clean_batch(df: pd.DataFrame) -> pd.DataFrame:
        df = df.dropna(subset=["sensor_id", "timestamp"])
        df = df[df["pm25"] >= 0]
        df = df[df["pm25"] <= 500]
        return df

    @staticmethod
    def aggregate_by_sensor(df: pd.DataFrame) -> pd.DataFrame:
        return df.groupby("sensor_id").mean(numeric_only=True)

    @staticmethod
    def filter_threshold(df: pd.DataFrame, column: str, min_val: float, max_val: float) -> pd.DataFrame:
        return df[(df[column] >= min_val) & (df[column] <= max_val)]
