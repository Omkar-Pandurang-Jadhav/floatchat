from fastapi import APIRouter, HTTPException, Query
import os
import numpy as np

from backend.services.argo_loader import ArgoLoader
from backend.utils.constants import NETCDF_BASE_PATH, OCEAN_FOLDER_MAP

router = APIRouter(prefix="/map", tags=["Map"])

@router.get("/float-path")
def get_float_path(
    ocean: str = Query(...),
    float_id: str = Query(...)
):
    ocean = ocean.lower()

    if ocean not in OCEAN_FOLDER_MAP:
        raise HTTPException(status_code=400, detail="Invalid ocean name")

    data_path = os.path.join(NETCDF_BASE_PATH, OCEAN_FOLDER_MAP[ocean])
    loader = ArgoLoader(data_path)

    trajectory = []

    # ----------------------------------
    # 1. Try trajectory file (_Rtraj.nc)
    # ----------------------------------
    traj_ds = loader.load_trajectory(float_id)

    if traj_ds is not None:
        lats = traj_ds["LATITUDE"].values
        lons = traj_ds["LONGITUDE"].values
        times = traj_ds["JULD"].values.astype("datetime64[D]").astype(str)

        for lat, lon, t in zip(lats, lons, times):
            if not np.isnan(lat) and not np.isnan(lon):
                trajectory.append({
                    "lat": float(lat),
                    "lon": float(lon),
                    "time": t
                })

    # ----------------------------------
    # 2. Fallback → profile positions
    # ----------------------------------
    if not trajectory:
        prof_ds = loader.load_profile(float_id)
        lat = prof_ds["LATITUDE"].values
        lon = prof_ds["LONGITUDE"].values
        times = prof_ds["JULD"].values.astype("datetime64[D]").astype(str)

        for la, lo, t in zip(lat, lon, times):
            if not np.isnan(la) and not np.isnan(lo):
                trajectory.append({
                    "lat": float(la),
                    "lon": float(lo),
                    "time": t
                })

    if not trajectory:
        raise HTTPException(status_code=404, detail="No position data available")

    # ----------------------------------
    # 3. Current position = last point
    # ----------------------------------
    last_point = trajectory[-1]

    return {
        "float_id": float_id,
        "current_position": {
            "lat": last_point["lat"],
            "lon": last_point["lon"]
        },
        "trajectory": trajectory
    }
