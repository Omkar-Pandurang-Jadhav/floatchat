import os

DATA_PATH = "data/netcdf/historical/indian_ocean_float"

files = os.listdir(DATA_PATH)
print("Found netCDF files:")
for f in files:
    print(f)

import xarray as xr

file_path = "data/netcdf/historical/indian_ocean_float/1901443_prof.nc"
ds = xr.open_dataset(file_path)

print(ds)
