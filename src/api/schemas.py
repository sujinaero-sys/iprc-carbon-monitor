from pydantic import BaseModel
from typing import Dict, Any, Optional

class IngestPayload(BaseModel):
    source: str
    data: Dict[str, Any]   # keys: electricity_kwh, diesel_l, etc.

class CalcResult(BaseModel):
    measured_id: int
    result: Dict[str, Any]
