from datetime import datetime
from backend.services.argo_loader import ArgoLoader
from backend.services.filter_engine import ScientificFilterEngine
from backend.services.visualization_engine import VisualizationEngine


DATA_PATH = "data/netcdf/historical/indian_ocean_float"
FLOAT_ID = "1901443"


def test_temperature_vs_depth():
    print("\n=== DAY 9: Temperature vs Depth Test ===")

    loader = ArgoLoader(DATA_PATH)
    ds = loader.load_profile(FLOAT_ID)

    filtered = ScientificFilterEngine.apply_filters(
        ds=ds,
        variable="temperature",
        start_date=datetime(2020, 1, 1),
        end_date=datetime(2023, 12, 31),
        min_depth=0,
        max_depth=200
    )

    graph = VisualizationEngine.profile_vs_depth(
        values=filtered["values"],
        depth=filtered["depth"],
        time=filtered["time"],
        label=filtered["label"]
    )

    print("Graph type:", graph["graph_type"])
    print("X label:", graph["x_label"])
    print("Y label:", graph["y_label"])
    print("Number of series:", len(graph["series"]))

    assert graph["graph_type"] == "profile"
    assert len(graph["series"]) > 0

    print("✅ Temperature vs Depth graph OK")
    
    series = graph["series"][0]

    print("\nSample X values (data):")
    print(series["x"][:10])

    print("\nSample Y values (depth):")
    print(series["y"][:10])



def test_salinity_vs_depth():
    print("\n=== DAY 9: Salinity vs Depth Test ===")

    loader = ArgoLoader(DATA_PATH)
    ds = loader.load_profile(FLOAT_ID)

    filtered = ScientificFilterEngine.apply_filters(
        ds=ds,
        variable="salinity",
        start_date=datetime(2020, 1, 1),
        end_date=datetime(2023, 12, 31),
        min_depth=0,
        max_depth=200
    )

    graph = VisualizationEngine.profile_vs_depth(
        values=filtered["values"],
        depth=filtered["depth"],
        time=filtered["time"],
        label=filtered["label"]
    )

    print("Number of series:", len(graph["series"]))
    assert len(graph["series"]) > 0

    print("✅ Salinity vs Depth graph OK")
    
    series = graph["series"][0]

    print("\nSample X values (data):")
    print(series["x"][:10])

    print("\nSample Y values (depth):")
    print(series["y"][:10])



if __name__ == "__main__":
    test_temperature_vs_depth()
    test_salinity_vs_depth()
