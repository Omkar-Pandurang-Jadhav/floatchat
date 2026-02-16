import numpy as np
from typing import Dict


class VisualizationEngine:
    """
    Converts filtered scientific data into graph-ready formats.
    Handles:
    - Profile vs Depth graphs (Day 9)
    - Time-series graphs (Day 10)
    """

    # -------------------------------------------------
    # PROFILE vs DEPTH (DAY 9)
    # -------------------------------------------------
    @staticmethod
    def profile_vs_depth(
        values: np.ndarray,
        depth: np.ndarray,
        time: np.ndarray,
        label: str,
        max_profiles: int = 1
    ) -> Dict:
        """
        Prepare Temperature/Salinity vs Depth graph data.
        """

        if values.size == 0 or depth.size == 0:
            return {
                "graph_type": "profile",
                "series": [],
                "message": "No data available for graph"
            }

        series = []

        for i in range(min(max_profiles, values.shape[0])):
            series.append({
                "name": f"Profile {str(time[i])}",
                "x": values[i].tolist(),
                "y": depth.tolist()
            })

        return {
            "graph_type": "profile",
            "x_label": label,
            "y_label": "Depth (decibar)",
            "invert_y": True,   # oceanographic convention
            "series": series
        }

    # -------------------------------------------------
    # TIME-SERIES (DAY 10)
    # -------------------------------------------------
    @staticmethod
    def time_series(
        values: np.ndarray,
        time: np.ndarray,
        label: str,
        aggregation: str = "mean",
        max_points: int = 500
    ) -> Dict:
        """
        Prepare Time-Series graph data (Temperature/Salinity vs Time).

        IMPORTANT:
        - Converts None -> np.nan before computation
        - Keeps output size optimized
        """

        if values.size == 0 or time.size == 0:
            return {
                "graph_type": "time_series",
                "series": [],
                "message": "No data available"
            }

        # -------------------------------------------------
        # Convert None -> np.nan for numerical computation
        # -------------------------------------------------
        numeric_values = np.array(values, dtype=float)

        # -------------------------------------------------
        # Aggregate per profile
        # -------------------------------------------------
        if aggregation == "mean":
            y_values = np.nanmean(numeric_values, axis=1)

        elif aggregation == "surface":
            y_values = numeric_values[:, 0]

        else:
            raise ValueError("Unsupported aggregation method")

        # -------------------------------------------------
        # Remove NaNs
        # -------------------------------------------------
        mask = ~np.isnan(y_values)
        time_clean = time[mask]
        y_clean = y_values[mask]

        if len(y_clean) == 0:
            return {
                "graph_type": "time_series",
                "series": [],
                "message": "No valid data after aggregation"
            }

        # -------------------------------------------------
        # Payload optimization
        # -------------------------------------------------
        if len(y_clean) > max_points:
            step = max(1, len(y_clean) // max_points)
            time_clean = time_clean[::step]
            y_clean = y_clean[::step]

        return {
            "graph_type": "time_series",
            "x_label": "Time",
            "y_label": label,
            "series": [
                {
                    "name": label,
                    "x": [str(t) for t in time_clean],
                    "y": y_clean.tolist()
                }
            ]
        }
