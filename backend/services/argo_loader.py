import os
from functools import lru_cache
import xarray as xr


class ArgoLoader:
    """
    Responsible for loading ARGO netCDF files (.nc)
    Uses lazy loading via xarray + in-memory caching.
    """

    def __init__(self, base_data_path: str):
        """
        base_data_path example:
        data/netcdf/historical/indian_ocean_float
        """
        self.base_data_path = base_data_path

    # -------------------------------------------------
    # INTERNAL CACHED LOADER
    # -------------------------------------------------
    @lru_cache(maxsize=32)
    def _cached_open(self, file_path: str) -> xr.Dataset:
        """
        Open netCDF file with LRU cache.
        Same file will not be reloaded again.
        """
        return xr.open_dataset(file_path)

    # -------------------------------------------------
    # PROFILE LOADER
    # -------------------------------------------------
    def load_profile(self, float_id: str) -> xr.Dataset:
        """
        Load a single ARGO profile netCDF file for a given float ID.
        Cached after first load.
        """
        filename = f"{float_id}_prof.nc"
        file_path = os.path.join(self.base_data_path, filename)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Profile file not found: {file_path}")

        try:
            return self._cached_open(file_path)
        except Exception as e:
            raise ValueError(f"Failed to open profile netCDF file: {e}")

    # -------------------------------------------------
    # TRAJECTORY LOADER
    # -------------------------------------------------
    def load_trajectory(self, float_id: str) -> xr.Dataset | None:
        """
        Load trajectory netCDF file if available.
        Cached after first load.
        """
        filename = f"{float_id}_Rtraj.nc"
        file_path = os.path.join(self.base_data_path, filename)

        if not os.path.exists(file_path):
            return None

        try:
            return self._cached_open(file_path)
        except Exception:
            return None

    # -------------------------------------------------
    # LIST AVAILABLE FLOATS
    # -------------------------------------------------
    def list_available_floats(self) -> list[str]:
        """
        Scan the base directory and return all float IDs
        that have a _prof.nc file.
        """
        if not os.path.exists(self.base_data_path):
            return []

        float_ids = []

        for file in os.listdir(self.base_data_path):
            if file.endswith("_prof.nc"):
                float_ids.append(file.replace("_prof.nc", ""))

        return sorted(float_ids)

    # -------------------------------------------------
    # LOAD MULTIPLE PROFILES
    # -------------------------------------------------
    def load_multiple_profiles(self, float_ids: list[str]) -> dict[str, xr.Dataset]:
        """
        Load multiple ARGO profile datasets.
        Uses cached loading internally.
        """
        datasets = {}

        for fid in float_ids:
            try:
                datasets[fid] = self.load_profile(fid)
            except Exception as e:
                print(f"[WARN] Skipping float {fid}: {e}")

        return datasets

    # -------------------------------------------------
    # LOAD PROFILE + TRAJECTORY TOGETHER
    # -------------------------------------------------
    def load_float_bundle(self, float_id: str) -> dict:
        """
        Load profile and trajectory together for a float.

        Returns:
            {
                "profile": xarray.Dataset,
                "trajectory": xarray.Dataset or None
            }
        """
        return {
            "profile": self.load_profile(float_id),
            "trajectory": self.load_trajectory(float_id)
        }
