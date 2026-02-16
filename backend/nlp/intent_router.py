from backend.nlp.intent_classifier import IntentType
from backend.services.argo_loader import ArgoLoader
from backend.services.filter_engine import ScientificFilterEngine
from backend.services.visualization_engine import VisualizationEngine
from backend.utils.constants import NETCDF_BASE_PATH, OCEAN_FOLDER_MAP
import os


class IntentRouter:
    """
    Routes intent to correct backend logic.
    """

    @staticmethod
    def handle(intent, query: str):
        # Hardcoded values for now (chat integration later)
        ocean = "indian"
        float_id = "1901443"
        variable = "temperature"

        data_path = os.path.join(
            NETCDF_BASE_PATH,
            OCEAN_FOLDER_MAP[ocean]
        )

        loader = ArgoLoader(data_path)
        ds = loader.load_profile(float_id)

        # -----------------------------
        # GRAPH: PROFILE vs DEPTH
        # -----------------------------
        if intent == IntentType.GRAPH_PROFILE:
            filtered = ScientificFilterEngine.apply_filters(
                ds=ds,
                variable=variable,
                min_depth=0,
                max_depth=200
            )

            graph = VisualizationEngine.profile_vs_depth(
                values=filtered["values"],
                depth=filtered["depth"],
                time=filtered["time"],
                label=filtered["label"]
            )

            return {
                "type": "graph",
                "graph_type": graph["graph_type"],
                "series_count": len(graph["series"]),
                "message": "Profile graph generated successfully"
            }

        # -----------------------------
        # GRAPH: TIME SERIES
        # -----------------------------
        if intent == IntentType.GRAPH_TIMESERIES:
            filtered = ScientificFilterEngine.apply_filters(
                ds=ds,
                variable=variable
            )

            graph = VisualizationEngine.time_series(
                values=filtered["values"],
                time=filtered["time"],
                label=filtered["label"]
            )

            return {
                "type": "graph",
                "graph_type": graph["graph_type"],
                "points": len(graph["series"][0]["x"]),
                "message": "Time-series graph generated successfully"
            }

        return {
            "type": "text",
            "message": "Intent detected but not handled yet"
        }
