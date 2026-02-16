from enum import Enum


# -----------------------------
# Intent Types (UNCHANGED)
# -----------------------------
class IntentType(str, Enum):
    GRAPH_PROFILE = "graph_profile"
    GRAPH_TIMESERIES = "graph_timeseries"
    MAP_TRAJECTORY = "map_trajectory"
    STATS = "stats"
    METADATA = "metadata"
    UNKNOWN = "unknown"


# -----------------------------
# Rule-based Intent Classifier
# -----------------------------
class IntentClassifier:
    """
    Detects user intent using keyword rules.
    Backward-compatible with Day 28.
    """

    @staticmethod
    def classify(message: str) -> IntentType:
        msg = message.lower()
        
        stats_keywords = [
            "average",
            "mean",
            "max",
            "min",
            "statistics",
            "stats"
        ]


        map_keywords = [
            "map",
            "location",
            "trajectory",
            "path",
            "position",
            "route"
        ]
        
        graph_keywords = [
            "show",
            "plot",
            "draw",
            "graph",
            "chart",
            "vs",
            "versus",
            "compare",
            "profile",
            "depth"
        ]

        timeseries_keywords = [
            "time",
            "trend",
            "over time",
            "timeseries",
            "history",
            "from",
            "between"
        ]

        
        
        # -----------------------------
        # STATS intent
        # -----------------------------
        if any(word in msg for word in stats_keywords):
            return IntentType.STATS

        # -----------------------------
        # GRAPH intents (UNCHANGED)
        # -----------------------------
        if any(word in msg for word in graph_keywords):
            if any(word in msg for word in timeseries_keywords):
                return IntentType.GRAPH_TIMESERIES
            return IntentType.GRAPH_PROFILE
        
        # -----------------------------
        # MAP intent
        # -----------------------------
        if any(word in msg for word in map_keywords):
            return IntentType.MAP_TRAJECTORY
        
        return IntentType.UNKNOWN

        
