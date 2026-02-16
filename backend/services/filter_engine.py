import numpy as np
import xarray as xr
from datetime import datetime


def safe_array(arr: np.ndarray):
    """
    Convert numpy array to JSON-safe values.
    Replaces NaN with None.
    """
    return np.where(np.isnan(arr), None, arr)


class ScientificFilterEngine:
    """
    Handles scientific filtering on ARGO netCDF datasets.
    Includes:
    - Time filtering (JULD)
    - Depth filtering (PRES_ADJUSTED)
    - Variable extraction (TEMP / PSAL / PRES)
    """

    # -------------------------------------------------
    # TIME FILTERING
    # -------------------------------------------------
    @staticmethod
    def filter_by_time(
        ds: xr.Dataset,
        start_date: datetime | None = None,
        end_date: datetime | None = None
    ) -> xr.Dataset:
        """
        Filter dataset by time range using JULD.

        JULD = days since 1950-01-01
        Filtering is applied along N_PROF dimension.
        """

        if start_date is None and end_date is None:
            return ds

        juld_time = ds["JULD"].values.astype("datetime64[D]")
        mask = np.ones(juld_time.shape, dtype=bool)

        if start_date:
            mask &= juld_time >= np.datetime64(start_date)

        if end_date:
            mask &= juld_time <= np.datetime64(end_date)

        # If nothing matches, return empty dataset safely
        if not mask.any():
            return ds.isel(N_PROF=[])

        return ds.isel(N_PROF=mask)

    # -------------------------------------------------
    # DEPTH FILTERING
    # -------------------------------------------------
    @staticmethod
    def filter_by_depth(
        ds: xr.Dataset,
        min_depth: float | None = None,
        max_depth: float | None = None
    ) -> xr.Dataset:
        """
        Filter dataset by depth range using PRES_ADJUSTED.
        Filtering is applied along N_LEVELS dimension.
        """

        if min_depth is None and max_depth is None:
            return ds

        if "PRES_ADJUSTED" not in ds:
            return ds  # fail-safe

        pressure = ds["PRES_ADJUSTED"].values

        # Mean pressure per depth level
        mean_pressure = np.nanmean(pressure, axis=0)

        mask = np.ones(mean_pressure.shape, dtype=bool)

        if min_depth is not None:
            mask &= mean_pressure >= min_depth

        if max_depth is not None:
            mask &= mean_pressure <= max_depth

        if not mask.any():
            return ds.isel(N_LEVELS=[])

        return ds.isel(N_LEVELS=mask)

    # -------------------------------------------------
    # VARIABLE SELECTION
    # -------------------------------------------------
    @staticmethod
    def select_variable(ds: xr.Dataset, variable: str) -> dict:
        """
        Extract requested scientific variable.

        Supported:
        - temperature
        - salinity
        - pressure
        """

        variable = variable.lower()

        if variable == "temperature":
            key = "TEMP_ADJUSTED"
            label = "Temperature (°C)"

        elif variable == "salinity":
            key = "PSAL_ADJUSTED"
            label = "Salinity (PSU)"

        elif variable == "pressure":
            key = "PRES_ADJUSTED"
            label = "Pressure (decibar)"

        else:
            raise ValueError(f"Unsupported variable: {variable}")

        if key not in ds:
            raise ValueError(f"Variable {key} not present in dataset")

        data = ds[key].values

        return {
            "data": data,
            "label": label,
            "shape": data.shape
        }

    # -------------------------------------------------
    # MAIN ENTRY POINT
    # -------------------------------------------------
    @staticmethod
    def apply_filters(
        ds: xr.Dataset,
        variable: str,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
        min_depth: float | None = None,
        max_depth: float | None = None
    ) -> dict:
        """
        Apply time + depth filters and extract scientific variable.

        This is the ONLY function that APIs / services should call.
        """

        # Step 1: Time filter
        ds = ScientificFilterEngine.filter_by_time(ds, start_date, end_date)

        # Step 2: Depth filter
        ds = ScientificFilterEngine.filter_by_depth(ds, min_depth, max_depth)

        # Step 3: Variable extraction
        var_data = ScientificFilterEngine.select_variable(ds, variable)

        # Step 4: Axes extraction
        time_axis = ds["JULD"].values.astype("datetime64[D]")

        if "PRES_ADJUSTED" in ds:
            depth_axis = np.nanmean(ds["PRES_ADJUSTED"].values, axis=0)
        else:
            depth_axis = np.array([])

        return {
            "variable": variable,
            "label": var_data["label"],
            "values": safe_array(var_data["data"]),
            "time": time_axis,
            "depth": safe_array(depth_axis),
            "shape": var_data["shape"]
        }
