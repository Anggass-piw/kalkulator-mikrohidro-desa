"""Hitung daya tersedia PLTMH dari head efektif dan debit air."""
G = 9.81


def net_head(gross_head_m, penstock_length_m=0.0, friction_factor=0.02, pipe_diameter_m=0.4, flow_m3s=0.5):
    """Kehilangan head mayor pada pipa pesat (Darcy-Weisbach)."""
    if penstock_length_m <= 0:
        return gross_head_m, 0.0
    area = 3.141592653589793 * pipe_diameter_m ** 2 / 4
    v = flow_m3s / area
    hf = friction_factor * (penstock_length_m / pipe_diameter_m) * (v ** 2 / (2 * G))
    return max(gross_head_m - hf, 0.0), hf


def hydraulic_power_kw(flow_m3s, head_m):
    return G * flow_m3s * head_m / 1000.0


def electrical_power_kw(flow_m3s, head_m, efficiency=0.75):
    return hydraulic_power_kw(flow_m3s, head_m) * efficiency


def annual_energy_kwh(power_kw, capacity_factor=0.65):
    return power_kw * 8760 * capacity_factor


if __name__ == "__main__":
    h, hf = net_head(25, penstock_length_m=60, pipe_diameter_m=0.5, flow_m3s=0.45)
    print("head efektif (m):", round(h, 2), "| kehilangan (m):", round(hf, 2),
          "| daya listrik (kW):", round(electrical_power_kw(0.45, h), 2))
