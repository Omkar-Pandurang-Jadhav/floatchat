from backend.nlp.intent_classifier import IntentType
from backend.nlp.graph_planner import GraphPlanner
from backend.services.stats_engine import StatsEngine
from backend.services.argo_loader import ArgoLoader
from backend.utils.constants import NETCDF_BASE_PATH, OCEAN_FOLDER_MAP
import os


class ChatController:
    def __init__(self):
        self.graph_planner = GraphPlanner()
        self.memory = {}  # session_id → context

    def handle_message(self, session_id, intent, entities):

        # =====================================================
        # 🔴 STATS INTENT — TERMINAL (MUST RUN FIRST)
        # =====================================================
        if intent == IntentType.STATS:

            ocean = entities.get("ocean", "indian")
            float_ids = entities.get("float_ids", [])
            variables = entities.get("variables", [])

            if not float_ids:
                return {
                    "type": "text",
                    "message": "Please specify a float ID to compute statistics."
                }

            if not variables:
                return {
                    "type": "text",
                    "message": "Please specify a variable (e.g., temperature)."
                }

            data_path = os.path.join(
                NETCDF_BASE_PATH,
                OCEAN_FOLDER_MAP[ocean]
            )

            loader = ArgoLoader(data_path)
            ds = loader.load_profile(float_ids[0])  # one float for now

            stats = StatsEngine.compute(
                ds=ds,
                variable=variables[0],
                start_date=entities.get("start_date"),
                end_date=entities.get("end_date"),
                min_depth=entities.get("min_depth"),
                max_depth=entities.get("max_depth")
            )

            # Save memory AFTER execution
            self.memory[session_id] = {
                "intent": intent,
                "entities": entities
            }

            return stats

        # =====================================================
        # CONTEXT MERGE (NON-STATS ONLY)
        # =====================================================
        last = self.memory.get(session_id)

        if last:
            merged = last["entities"].copy()

            for key, value in entities.items():
                if value is not None and value != []:
                    merged[key] = value

            entities = merged

            if intent == IntentType.UNKNOWN:
                intent = last["intent"]

        # =====================================================
        # MAP
        # =====================================================
        if intent == IntentType.MAP_TRAJECTORY:
            self.memory[session_id] = {
                "intent": intent,
                "entities": entities
            }

            return {
                "type": "map",
                "payload": {"message": "Map logic will be here"}
            }

        # =====================================================
        # GRAPH
        # =====================================================
        if intent in (
            IntentType.GRAPH_PROFILE,
            IntentType.GRAPH_TIMESERIES
        ):
            graph = self.graph_planner.plan(
                intent=intent,
                entities=entities
            )

            self.memory[session_id] = {
                "intent": intent,
                "entities": entities
            }

            return {
                "type": "graph",
                "payload": graph
            }

        # =====================================================
        # FALLBACK
        # =====================================================
        return {
            "type": "text",
            "message": "I need more information."
        }
