from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.sql import func
from src.db.base import Base

class Measurement(Base):
    __tablename__ = "measurements"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    source = Column(String, index=True)   # e.g., sensor, csv, mqtt
    data = Column(JSON)                   # raw payload
    calculated = Column(JSON)             # calculation result (scope breakdown, totals)
