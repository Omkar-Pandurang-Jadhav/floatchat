import numpy as np
from backend.services.filter_engine import ScientificFilterEngine


class StatsEngine:
    """
    Computes summary statistics on scientific data.
    """

    @staticmethod
    def compute(
        ds,
        variable: str,
        start_date=None,
        end_date=None,
        min_depth=None,
        max_depth=None
    ) -> dict:
        """
        Returns mean, min, max, variance for a variable.
        """

        # Apply existing filters (REUSE your work)
        filtered = ScientificFilterEngine.apply_filters(
            ds=ds,
            variable=variable,
            start_date=start_date,
            end_date=end_date,
            min_depth=min_depth,
            max_depth=max_depth
        )

        values = np.array(filtered["values"], dtype=float)

        # Flatten & remove NaN
        flat = values.flatten()
        flat = flat[~np.isnan(flat)]

        if flat.size == 0:
            return {
                "type": "text",
                "message": "No data available to compute statistics."
            }

        return {
            "type": "stats",
            "variable": variable,
            "count": int(flat.size),
            "mean": float(np.mean(flat)),
            "min": float(np.min(flat)),
            "max": float(np.max(flat)),
            "variance": float(np.var(flat))
        }
