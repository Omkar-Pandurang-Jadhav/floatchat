class GraphFallback:
    """
    Generates user-friendly explanations when graph creation is not possible.
    """

    @staticmethod
    def missing_variable():
        return {
            "type": "text",
            "message": (
                "I can create a graph, but you didn't mention what to plot.\n\n"
                "Example queries:\n"
                "- Show temperature vs depth\n"
                "- Plot salinity over time\n"
                "- Compare temperature and salinity"
            )
        }

    @staticmethod
    def missing_time_range():
        return {
            "type": "text",
            "message": (
                "To plot a time-series graph, I need a time range.\n\n"
                "Example:\n"
                "- Show temperature from 2020 to 2023"
            )
        }

    @staticmethod
    def unsupported_variable(var):
        return {
            "type": "text",
            "message": (
                f"I don't currently support '{var}' for graphing.\n\n"
                "Supported variables include:\n"
                "- temperature\n"
                "- salinity\n"
                "- pressure\n\n"
                "More variables will be added soon."
            )
        }

    @staticmethod
    def generic_error():
        return {
            "type": "text",
            "message": (
                "I understood your question, but I can't generate a graph from it.\n\n"
                "Try being more specific, for example:\n"
                "- Show temperature vs depth\n"
                "- Plot salinity over time"
            )
        }
