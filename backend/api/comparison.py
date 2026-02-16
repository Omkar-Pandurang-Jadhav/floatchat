from fastapi import APIRouter, Query, HTTPException
from backend.services.comparison_engine import ComparisonEngine

router = APIRouter(prefix="/comparison", tags=["Comparison"])


@router.get("/floats")
def compare_floats(
    ocean: str,
    float_ids: str,
    variable: str
):
    """
    Example:
    /comparison/floats?ocean=indian&float_ids=1901443,1901510&variable=temperature
    """

    ids = float_ids.split(",")

    if len(ids) < 2:
        raise HTTPException(400, "Need at least 2 floats")

    result = ComparisonEngine.compare_floats(
        ocean=ocean,
        float_ids=ids,
        variable=variable
    )

    return result
