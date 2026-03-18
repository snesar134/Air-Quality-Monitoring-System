import plotly.express as px
import pandas as pd


class MapVisualizer:
    def __init__(self, thresholds: dict, map_config: dict):
        self.thresholds = thresholds
        self.map_config = map_config

    def create_map(self, data: list[dict]) -> str:
        df = pd.DataFrame(data)

        if df.empty:
            return "<h3>No sensor data available</h3>"

        def classify(pm25):
            if pm25 is None:
                return "No Data"
            if pm25 <= self.thresholds["pm25_safe"]:
                return "Safe"
            if pm25 <= self.thresholds["pm25_moderate"]:
                return "Moderate"
            if pm25 <= self.thresholds["pm25_danger"]:
                return "Unhealthy"
            return "Dangerous"

        df["pm25"] = df["reading"].apply(lambda r: r.get("pm25") if r else None)
        df["category"] = df["pm25"].apply(classify)

        fig = px.scatter_mapbox(
            df,
            lat="lat",
            lon="lon",
            color="category",
            zoom=self.map_config["default_zoom"],
            mapbox_style=self.map_config["map_style"],
            hover_data=["id", "pm25"],
        )

        return fig.to_html(full_html=True, include_plotlyjs="cdn")
