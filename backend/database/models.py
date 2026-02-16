from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean
from datetime import datetime
from backend.database.connection import Base


class FloatMetadata(Base):
    __tablename__ = "float_metadata"

    float_id = Column(String, primary_key=True, index=True)

    ocean = Column(String, index=True)

    first_date = Column(DateTime)
    last_date = Column(DateTime)

    last_lat = Column(Float)
    last_lon = Column(Float)

    total_profiles = Column(Integer)

    has_trajectory = Column(Boolean, default=False)

    source = Column(String)

    updated_at = Column(DateTime, default=datetime.utcnow)
