import numpy as np
import xarray as xr
from typing import Dict, List


class MapEngine:
    """
    Handles map-related data preparation:
    - Float trajectories
    - Position fallback using profile data
    """

    # -------------------------------------------------
    # PRIMARY: Trajectory-based path
    # -------------------------------------------------
    @staticmethod
    def extract_trajectory(traj_ds: xr.Dataset) -> Dict:
        """
        Extract lat/lon/time from trajectory netCDF file.
        """

        lat = traj_ds["LATITUDE"].values
        lon = traj_ds["LONGITUDE"].values
        time = traj_ds["JULD"].values.astype("datetime64[D]")

        # Remove invalid points
        mask = (
            ~np.isnan(lat) &
            ~np.isnan(lon)
        )

        lat = lat[mask]
        lon = lon[mask]
        time = time[mask]

        return {
            "source": "trajectory",
            "points": [
                {
                    "lat": float(lat[i]),
                    "lon": float(lon[i]),
                    "time": str(time[i])
                }
                for i in range(len(lat))
            ]
        }

    # -------------------------------------------------
    # FALLBACK: Profile-based path
    # -------------------------------------------------
    @staticmethod
    def extract_profile_positions(prof_ds: xr.Dataset) -> Dict:
        """
        Extract positions from profile netCDF file.
        Used when trajectory file is missing.
        """

        lat = prof_ds["LATITUDE"].values
        lon = prof_ds["LONGITUDE"].values
        time = prof_ds["JULD_LOCATION"].values.astype("datetime64[D]")

        mask = (
            ~np.isnan(lat) &
            ~np.isnan(lon)
        )

        lat = lat[mask]
        lon = lon[mask]
        time = time[mask]

        return {
            "source": "profile",
            "points": [
                {
                    "lat": float(lat[i]),
                    "lon": float(lon[i]),
                    "time": str(time[i])
                }
                for i in range(len(lat))
            ]
        }

    # -------------------------------------------------
    # MAIN ENTRY POINT
    # -------------------------------------------------
    @staticmethod
    def build_float_path(
        profile_ds: xr.Dataset,
        trajectory_ds: xr.Dataset | None = None
    ) -> Dict:
        """
        Build float trajectory with fallback logic.
        """

        if trajectory_ds is not None:
            try:
                return MapEngine.extract_trajectory(trajectory_ds)
            except Exception:
                pass  # fallback silently

        return MapEngine.extract_profile_positions(profile_ds)
