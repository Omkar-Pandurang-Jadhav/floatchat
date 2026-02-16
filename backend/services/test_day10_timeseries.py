from datetime import datetime
from backend.services.argo_loader import ArgoLoader
from backend.services.filter_engine import ScientificFilterEngine
from backend.services.visualization_engine import VisualizationEngine


DATA_PATH = "data/netcdf/historical/indian_ocean_float"
FLOAT_ID = "1901443"


def test_temperature_time_series():
    print("\n=== DAY 10: Temperature vs Time ===")

    loader = ArgoLoader(DATA_PATH)
    ds = loader.load_profile(FLOAT_ID)

    filtered = ScientificFilterEngine.apply_filters(
        ds=ds,
        variable="temperature",
        start_date=datetime(2015, 1, 1),
        end_date=datetime(2023, 12, 31)
    )

    graph = VisualizationEngine.time_series(
        values=filtered["values"],
        time=filtered["time"],
        label=filtered["label"],
        aggregation="mean"
    )

    series = graph["series"][0]

    print("Graph type:", graph["graph_type"])
    print("Number of points:", len(series["x"]))
    print("Sample times:", series["x"][:5])
    print("Sample values:", series["y"][:5])

    assert graph["graph_type"] == "time_series"
    assert len(series["x"]) > 0

    print("✅ Temperature time-series OK")


if __name__ == "__main__":
    test_temperature_time_series()
