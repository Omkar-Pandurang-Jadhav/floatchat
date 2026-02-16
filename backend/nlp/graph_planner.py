from backend.nlp.intent_classifier import IntentType
from backend.nlp.fallback import GraphFallback


class GraphPlanner:
    """
    Decides what type of graph should be generated dynamically.
    """

    @staticmethod
    def plan(intent: IntentType, entities: dict) -> dict:

        # -----------------------------
        # SAFE FLOAT IDS
        # -----------------------------
        float_ids = list(set(entities.get("float_ids", [])))

        variables = entities.get("variables", [])
        start_date = entities.get("start_date")
        end_date = entities.get("end_date")
        min_depth = entities.get("min_depth")
        max_depth = entities.get("max_depth")

        # -----------------------------
        # VALID GRAPH INTENTS
        # -----------------------------
        if intent not in (
            IntentType.GRAPH_PROFILE,
            IntentType.GRAPH_TIMESERIES
        ):
            return {
                "type": "noop",
                "message": "No graph requested"
            }

        # -----------------------------
        # VALIDATIONS
        # -----------------------------
        if not variables:
            return GraphFallback.missing_variable()

        for v in variables:
            if v not in ["temperature", "salinity", "pressure"]:
                return GraphFallback.unsupported_variable(v)

        # -----------------------------
        # 🔥 COMPARISON LOGIC (NEW)
        # -----------------------------
        if len(float_ids) >= 2:

            # comparison time-series
            if start_date or end_date:
                return {
                    "type": "graph",
                    "graph_type": "comparison_time_series",
                    "variables": variables,
                    "float_ids": float_ids,
                    "start_date": start_date,
                    "end_date": end_date,
                    "min_depth": min_depth,
                    "max_depth": max_depth
                }

            # comparison depth-profile
            return {
                "type": "graph",
                "graph_type": "comparison_profile",
                "variables": variables,
                "float_ids": float_ids,
                "min_depth": min_depth,
                "max_depth": max_depth
            }

        # -----------------------------
        # SINGLE FLOAT LOGIC (UNCHANGED)
        # -----------------------------
        if intent == IntentType.GRAPH_PROFILE:
            return {
                "type": "graph",
                "graph_type": "profile",
                "variables": variables,
                "float_ids": float_ids,
                "min_depth": min_depth,
                "max_depth": max_depth
            }

        if intent == IntentType.GRAPH_TIMESERIES:
            if not start_date and not end_date:
                return GraphFallback.missing_time_range()

            return {
                "type": "graph",
                "graph_type": "time_series",
                "variables": variables,
                "float_ids": float_ids,
                "start_date": start_date,
                "end_date": end_date
            }

        return GraphFallback.generic_error()
