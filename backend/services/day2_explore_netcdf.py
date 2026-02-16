import xarray as xr

file_path = "data/netcdf/historical/indian_ocean_float/1901443_prof.nc"
ds = xr.open_dataset(file_path)

print("VARIABLES:")
print(list(ds.data_vars))

print("\nDIMENSIONS:")
print(ds.dims)
profile_index = 0  # first profile

temp = ds["TEMP_ADJUSTED"][profile_index].values
pres = ds["PRES_ADJUSTED"][profile_index].values

print("Temperature values:", temp[:10])
print("Pressure values:", pres[:10])

time = ds["JULD"][profile_index].values
lat = ds["LATITUDE"][profile_index].values
lon = ds["LONGITUDE"][profile_index].values

print("Time:", time)
print("Lat:", lat)
print("Lon:", lon)


traj = xr.open_dataset(
    "data/netcdf/historical/indian_ocean_float/1901443_Rtraj.nc"
)

print(traj.data_vars)
