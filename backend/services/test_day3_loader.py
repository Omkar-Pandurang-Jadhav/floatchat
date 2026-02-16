import sys; print(sys.path)

from backend.services.argo_loader import ArgoLoader

DATA_PATH = "data/netcdf/historical/indian_ocean_float"

loader = ArgoLoader(DATA_PATH)

ds = loader.load_profile("1901443")
print(ds)

traj = loader.load_trajectory("1901443")
print("Trajectory loaded:", traj is not None)
