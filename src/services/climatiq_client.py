# optional: call Climatiq to get emission factors or calculation result
import os
import httpx
from src.config import CLIMATIQ_API_KEY

BASE = "https://beta3.api.climatiq.io"

async def estimate_emission_from_activity(activity_name, amount, unit):
    if not CLIMATIQ_API_KEY:
        return None
    headers = {"Authorization": f"Bearer {CLIMATIQ_API_KEY}"}
    payload = {
        "emission_factor": {
            "activity_id": activity_name
        },
        "parameters": {
            "amount": amount,
            "unit": unit
        }
    }
    async with httpx.AsyncClient() as client:
        res = await client.post(f"{BASE}/estimate", json=payload, headers=headers, timeout=30)
        if res.status_code == 200:
            return res.json()
    return None
