from fastapi import APIRouter, Query, HTTPException
from backend.database.connection import get_db
from backend.database import crud

router = APIRouter(prefix="/metadata", tags=["Metadata"])


@router.get("/floats")
def list_floats(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=100, description="Items per page")
):
    """
    Paginated list of ARGO floats metadata.

    Example:
    GET /metadata/floats?page=1&limit=10
    """

    try:
        db = next(get_db())

        total = crud.count_floats(db)
        floats = crud.get_floats_paginated(
            db=db,
            page=page,
            limit=limit
        )

        return {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit,
            "results": floats
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch float metadata: {e}"
        )
