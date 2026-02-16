from sqlalchemy.orm import Session
from backend.database.models import FloatMetadata


# --------------------------------------
# INSERT / UPDATE
# --------------------------------------
def upsert_float_metadata(db: Session, data: dict):
    """
    Insert or update float metadata.
    """
    existing = db.query(FloatMetadata).filter(
        FloatMetadata.float_id == data["float_id"]
    ).first()

    if existing:
        for key, value in data.items():
            setattr(existing, key, value)
    else:
        new_float = FloatMetadata(**data)
        db.add(new_float)

    db.commit()


# --------------------------------------
# READ (SINGLE)
# --------------------------------------
def get_float_by_id(db: Session, float_id: str):
    """
    Fetch metadata for a single float.
    """
    return db.query(FloatMetadata).filter(
        FloatMetadata.float_id == float_id
    ).first()


# --------------------------------------
# PAGINATION (DAY 22)
# --------------------------------------
def get_floats_paginated(
    db: Session,
    page: int,
    limit: int
):
    """
    Fetch paginated float metadata.

    Args:
        page: page number (1-based)
        limit: items per page

    Returns:
        List of FloatMetadata rows
    """
    offset = (page - 1) * limit

    return (
        db.query(FloatMetadata)
        .order_by(FloatMetadata.float_id)
        .offset(offset)
        .limit(limit)
        .all()
    )


def count_floats(db: Session):
    """
    Return total number of floats.
    """
    return db.query(FloatMetadata).count()
