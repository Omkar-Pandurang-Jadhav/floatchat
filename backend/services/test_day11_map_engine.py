from backend.services.argo_loader import ArgoLoader
from backend.services.map_engine import MapEngine

DATA_PATH = "data/netcdf/historical/indian_ocean_float"
FLOAT_ID = "1901443"


def test_map_engine():
    print("\n=== DAY 11: Map Engine Test ===")

    loader = ArgoLoader(DATA_PATH)

    profile_ds = loader.load_profile(FLOAT_ID)
    trajectory_ds = loader.load_trajectory(FLOAT_ID)

    path = MapEngine.build_float_path(
        profile_ds=profile_ds,
        trajectory_ds=trajectory_ds
    )

    print("Source:", path["source"])
    print("Total points:", len(path["points"]))
    print("Sample points:", path["points"][:3])

    assert len(path["points"]) > 0
    assert "lat" in path["points"][0]
    assert "lon" in path["points"][0]

    print("✅ Map engine working correctly")


if __name__ == "__main__":
    test_map_engine()
