"""Estimasi CAPEX, LCOE, dan payback PLTMH desa."""
from head_flow_power import annual_energy_kwh


def lcoe(power_kw, capex_per_kw=35_000_000, om_pct=0.015, capacity_factor=0.65, years=20, discount_rate=0.08, tariff_rp_kwh=1500):
    capex = power_kw * capex_per_kw
    annual_kwh = annual_energy_kwh(power_kw, capacity_factor)
    om = capex * om_pct
    disc_sum_kwh = sum(annual_kwh * (1 - 0.005) ** y / (1 + discount_rate) ** y for y in range(years))
    disc_cost = capex + sum(om / (1 + discount_rate) ** (y + 1) for y in range(years))
    lcoe_rp = disc_cost / disc_sum_kwh
    annual_saving = annual_kwh * tariff_rp_kwh
    cumulative, payback = -capex, None
    for y in range(years):
        cumulative += (annual_saving - om) * (1 - 0.005) ** y
        if payback is None and cumulative >= 0:
            payback = y + (-(cumulative - (annual_saving - om)) / (annual_saving - om))
    return {"power_kw": round(power_kw, 1), "capex_rp": round(capex, 0), "annual_kwh": round(annual_kwh, 0),
            "lcoe_rp_kwh": round(lcoe_rp, 1), "annual_saving_rp": round(annual_saving, 0),
            "payback_years": round(payback, 2) if payback is not None else None}


if __name__ == "__main__":
    print(lcoe(75))
