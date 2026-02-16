from backend.services.argo_loader import ArgoLoader

DATA_PATH = "data/netcdf/historical/indian_ocean_float"

loader = ArgoLoader(DATA_PATH)

# 1. List floats
float_ids = loader.list_available_floats()
print("Available floats:", float_ids)

# 2. Load all profiles
datasets = loader.load_multiple_profiles(float_ids)
print(f"Loaded {len(datasets)} profile datasets")

# 3. Load profile + trajectory for each float
for fid in float_ids:
    bundle = loader.load_float_bundle(fid)
    has_traj = bundle["trajectory"] is not None
    print(f"Float {fid} → trajectory available: {has_traj}")
