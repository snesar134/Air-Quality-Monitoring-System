import pandas as pd
import plotly.graph_objects as go


class TemporalVisualizer:
    def create_time_series(self, df: pd.DataFrame, sensor_id: str) -> str:
        fig = go.Figure()

        for pollutant in ["pm25", "pm10", "no2", "o3"]:
            if pollutant in df.columns:
                fig.add_trace(
                    go.Scatter(
                        x=df["timestamp"],
                        y=df[pollutant],
                        mode="lines",
                        name=pollutant.upper(),
                    )
                )

        fig.update_layout(
            title=f"Historical Air Quality — {sensor_id}",
            xaxis=dict(rangeslider=dict(visible=True)),
            hovermode="x unified",
        )

        return fig.to_html(full_html=True, include_plotlyjs="cdn")

    def create_distribution_chart(
        self, df: pd.DataFrame, thresholds: dict, year: int, month: int
    ) -> str:
        df = df[(df["timestamp"].dt.year == year) & (df["timestamp"].dt.month == month)]
        if df.empty:
            raise ValueError("No data for given period")

        def categorize(val):
            if val <= thresholds["pm25_safe"]:
                return "Safe"
            if val <= thresholds["pm25_moderate"]:
                return "Moderate"
            if val <= thresholds["pm25_danger"]:
                return "Unhealthy"
            return "Dangerous"

        df["category"] = df["pm25"].apply(categorize)

        grouped = (
            df.groupby(["province", "category"])
            .size()
            .groupby(level=0)
            .apply(lambda x: 100 * x / x.sum())
            .reset_index(name="percentage")
        )

        fig = go.Figure()
        for cat in ["Safe", "Moderate", "Unhealthy", "Dangerous"]:
            subset = grouped[grouped["category"] == cat]
            fig.add_bar(
                x=subset["province"],
                y=subset["percentage"],
                name=cat,
            )

        fig.update_layout(
            barmode="stack",
            yaxis=dict(range=[0, 100], title="Percentage"),
            title=f"Province Distribution — {year}-{month:02d}",
        )

        return fig.to_html(full_html=True, include_plotlyjs="cdn")
