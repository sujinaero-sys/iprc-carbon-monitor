import json
from pathlib import Path
from decimal import Decimal

EF_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "emission_factors.json"

def load_local_factors():
    with open(EF_PATH, "r") as f:
        return json.load(f)

LOCAL_FACTORS = load_local_factors()

def get_factor(key, override=None):
    if override is not None:
        return float(override)
    return float(LOCAL_FACTORS.get(key, {}).get("default_factor", 0.0))

def calculate_emissions(payload):
    """
    payload is a dict with keys like:
    { "electricity_kwh": 100, "diesel_l": 20, "vehicle_km": 150 }
    Returns: dict with per-category emissions and total
    """
    results = {}
    total = 0.0
    for k, v in payload.items():
        if v is None:
            continue
        # support nested values: {"value": 10, "factor_override": 0.5}
        value = v
        override = None
        if isinstance(v, dict):
            value = v.get("value", 0)
            override = v.get("factor_override")
        try:
            val_num = float(value)
        except Exception:
            val_num = 0.0
        factor = get_factor(k, override)
        co2e = val_num * factor
        results[k] = {"activity": val_num, "factor": factor, "co2e": round(co2e,4)}
        total += co2e
    results["total_kgCO2e"] = round(total,4)
    return results
