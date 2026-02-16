from fastapi import APIRouter, Query
import os
import math

from backend.services.visualization_engine import VisualizationEngine
from backend.services.argo_loader import ArgoLoader
from backend.services.filter_engine import ScientificFilterEngine
from backend.utils.constants import NETCDF_BASE_PATH, OCEAN_FOLDER_MAP
from backend.utils.validators import (
    validate_ocean,
    validate_variable,
    parse_date,
    validate_depth
)
from backend.utils.error_handlers import AppError

router = APIRouter(prefix="/scientific", tags=["Scientific Data"])


# -------------------------------------------------
# JSON-safe helper
# -------------------------------------------------
def json_safe(value):
    """
    Convert values to JSON-safe format.
    - NaN -> None
    """
    if isinstance(value, float) and math.isnan(value):
        return None
    return value


# -------------------------------------------------
# Scientific Profile API
# -------------------------------------------------
@router.get("/profile")
def get_scientific_profile(
    ocean: str = Query(..., description="indian | pacific | atlantic | southern"),
    float_id: str = Query(..., description="ARGO float ID"),
    variable: str = Query(..., description="temperature | salinity | pressure"),
    start_date: str | None = Query(None, description="YYYY-MM-DD"),
    end_date: str | None = Query(None, description="YYYY-MM-DD"),
    min_depth: float | None = Query(None, ge=0),
    max_depth: float | None = Query(None, ge=0),
):
    """
    Return filtered scientific profile data for a float.
    """

    # -------------------------------
    # Validation layer (DAY 13)
    # -------------------------------
    ocean = validate_ocean(ocean)
    variable = validate_variable(variable)
    start_dt = parse_date(start_date)
    end_dt = parse_date(end_date)
    validate_depth(min_depth, max_depth)

    # -------------------------------
    # Resolve data path dynamically
    # -------------------------------
    if ocean not in OCEAN_FOLDER_MAP:
        raise AppError("Invalid ocean name")

    data_path = os.path.join(
        NETCDF_BASE_PATH,
        OCEAN_FOLDER_MAP[ocean]
    )

    if not os.path.exists(data_path):
        raise AppError("Ocean data directory not found", status_code=500)

    # -------------------------------
    # Load dataset
    # -------------------------------
    loader = ArgoLoader(data_path)

    try:
        ds = loader.load_profile(float_id)
    except FileNotFoundError:
        raise AppError("Float not found", status_code=404)

    # -------------------------------
    # Apply scientific filters
    # -------------------------------
    result = ScientificFilterEngine.apply_filters(
        ds=ds,
        variable=variable,
        start_date=start_dt,
        end_date=end_dt,
        min_depth=min_depth,
        max_depth=max_depth
    )

    # -------------------------------
    # JSON-safe response
    # -------------------------------
    # -------------------------------
# Convert to graph-ready format
# -------------------------------
    if variable in ["temperature", "salinity", "pressure"]:
        graph = VisualizationEngine.profile_vs_depth(
            values=result["values"],
            depth=result["depth"],
            time=result["time"],
            label=result["label"]
        )
    else:
        graph = {
            "message": "Unsupported visualization"
        }

    return graph

