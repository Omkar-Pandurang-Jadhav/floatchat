import numpy as np
from backend.services.filter_engine import ScientificFilterEngine
from backend.services.argo_loader import ArgoLoader
from backend.utils.constants import NETCDF_BASE_PATH, OCEAN_FOLDER_MAP


class ComparisonEngine:
    """
    Handles float-to-float and region-to-region comparisons.
    """

    @staticmethod
    def compare_floats(
        ocean: str,
        float_ids: list[str],
        variable: str,
        min_depth=None,
        max_depth=None,
        start_date=None,
        end_date=None
    ):
        """
        Compare same variable across multiple floats.
        """

        data_path = f"{NETCDF_BASE_PATH}/{OCEAN_FOLDER_MAP[ocean]}"
        loader = ArgoLoader(data_path)

        series = []

        for fid in float_ids:
            ds = loader.load_profile(fid)

            filtered = ScientificFilterEngine.apply_filters(
                ds=ds,
                variable=variable,
                min_depth=min_depth,
                max_depth=max_depth,
                start_date=start_date,
                end_date=end_date
            )

            # mean per profile → then mean across time
            values = np.nanmean(filtered["values"], axis=1)
            mean_value = float(np.nanmean(values))

            series.append({
                "name": f"Float {fid}",
                "value": mean_value
            })

        return {
            "graph_type": "comparison",
            "x_label": "Float",
            "y_label": variable,
            "series": series
        }

    @staticmethod
    def compare_regions(
        oceans: list[str],
        variable: str,
        sample_float_ids: dict
    ):
        """
        Compare regions using representative floats.
        """

        series = []

        for ocean in oceans:
            data_path = f"{NETCDF_BASE_PATH}/{OCEAN_FOLDER_MAP[ocean]}"
            loader = ArgoLoader(data_path)

            float_id = sample_float_ids[ocean]
            ds = loader.load_profile(float_id)

            filtered = ScientificFilterEngine.apply_filters(
                ds=ds,
                variable=variable
            )

            mean_val = float(np.nanmean(filtered["values"]))

            series.append({
                "name": ocean.capitalize(),
                "value": mean_val
            })

        return {
            "graph_type": "comparison",
            "x_label": "Region",
            "y_label": variable,
            "series": series
        }
