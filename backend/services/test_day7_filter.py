from datetime import datetime
from backend.services.argo_loader import ArgoLoader
from backend.services.filter_engine import ScientificFilterEngine


# -------------------------------------------------
# CONFIG
# -------------------------------------------------
DATA_PATH = "data/netcdf/historical/indian_ocean_float"
FLOAT_ID = "1901443"   # use any float you have


def test_filter_engine():
    print("\n==============================")
    print(" DAY 7 – FILTER ENGINE TEST ")
    print("==============================\n")

    # -------------------------------------------------
    # 1. Load original dataset
    # -------------------------------------------------
    loader = ArgoLoader(DATA_PATH)
    ds = loader.load_profile(FLOAT_ID)

    print("Original dataset loaded")
    print(f"Total profiles (N_PROF): {ds.dims['N_PROF']}")
    print(f"Total depth levels (N_LEVELS): {ds.dims['N_LEVELS']}")

    # -------------------------------------------------
    # 2. Apply scientific filters
    # -------------------------------------------------
    result = ScientificFilterEngine.apply_filters(
        ds=ds,
        variable="temperature",
        start_date=datetime(2020, 1, 1),
        end_date=datetime(2023, 12, 31),
        min_depth=0,
        max_depth=200
    )

    values = result["values"]
    time = result["time"]
    depth = result["depth"]

    # -------------------------------------------------
    # 3. Validate shapes
    # -------------------------------------------------
    print("\nFiltered output:")
    print("Returned data shape (profiles x depth):", values.shape)

    if values.size == 0:
        raise ValueError("❌ No data returned after filtering!")

    # -------------------------------------------------
    # 4. Validate time filtering
    # -------------------------------------------------
    print("\nTime validation:")
    print("Filtered time range:", time.min(), "→", time.max())

    if time.min() < datetime(2020, 1, 1).date():
        raise ValueError("❌ Time filter failed (start_date)")

    if time.max() > datetime(2023, 12, 31).date():
        raise ValueError("❌ Time filter failed (end_date)")

    # -------------------------------------------------
    # 5. Validate depth filtering
    # -------------------------------------------------
    print("\nDepth validation:")
    print("Filtered depth range:", depth.min(), "→", depth.max())

    if depth.min() < 0 or depth.max() > 200:
        raise ValueError("❌ Depth filter failed!")

    # -------------------------------------------------
    # 6. Validate temperature values
    # -------------------------------------------------
    print("\nSample temperature values")
    print("(First profile, first 10 depths):")
    print(values[0][:10])

    if values.dtype.kind not in ["f", "i"]:
        raise ValueError("❌ Temperature data is not numeric!")

    # -------------------------------------------------
    # 7. Final success message
    # -------------------------------------------------
    print("\n✅ Temperature data extracted correctly")
    print("✅ Time filtering works")
    print("✅ Depth filtering works")
    print("\n🎉 DAY 7 FILTER ENGINE TEST PASSED 🎉\n")


if __name__ == "__main__":
    test_filter_engine()
