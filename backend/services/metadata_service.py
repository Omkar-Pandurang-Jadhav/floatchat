from datetime import datetime
import numpy as np
import xarray as xr


class MetadataExtractor:
    """
    Extracts float-level metadata from ARGO netCDF datasets.
    """

    @staticmethod
    def extract(profile_ds: xr.Dataset, float_id: str, ocean: str, has_trajectory: bool) -> dict:
        """
        Extract metadata dictionary from a profile dataset.
        """

        # Time (JULD is days since 1950-01-01)
        juld = profile_ds["JULD"].values
        juld = juld[~np.isnan(juld)]

        first_date = np.min(juld).astype("datetime64[D]").astype(datetime)
        last_date = np.max(juld).astype("datetime64[D]").astype(datetime)

        # Position
        lat = profile_ds["LATITUDE"].values
        lon = profile_ds["LONGITUDE"].values

        last_lat = float(lat[~np.isnan(lat)][-1])
        last_lon = float(lon[~np.isnan(lon)][-1])

        total_profiles = profile_ds.dims.get("N_PROF", 0)

        return {
            "float_id": float_id,
            "ocean": ocean,
            "first_date": first_date,
            "last_date": last_date,
            "last_lat": last_lat,
            "last_lon": last_lon,
            "total_profiles": total_profiles,
            "has_trajectory": has_trajectory,
            "source": "NOAA",
            "updated_at": datetime.utcnow(),
        }
