from src.core.calculator import calculate_emissions
def test_calc_simple():
    payload = {"electricity_kwh": 100, "diesel_l": 20}
    res = calculate_emissions(payload)
    assert "total_kgCO2e" in res
    assert res["electricity_kwh"]["co2e"] == round(100 * res["electricity_kwh"]["factor"],4)
