"""CLI kalkulator PLTMH desa: hitung head efektif, daya, turbin, dan LCOE."""
import argparse
from head_flow_power import net_head, electrical_power_kw, hydraulic_power_kw
from turbine_selector import select_turbines
from lcoe_estimator import lcoe


def run(head_m=25.0, flow_m3s=0.45, penstock_length_m=60.0, pipe_diameter_m=0.5, tariff=1500.0):
    h_net, hf = net_head(head_m, penstock_length_m, pipe_diameter_m=pipe_diameter_m, flow_m3s=flow_m3s)
    turbines = select_turbines(h_net, flow_m3s)
    if turbines:
        best = turbines[0]; eff = best["efficiency"]; power = best["estimated_power_kw"]; name = best["name"]
    else:
        eff, power, name = 0.70, round(electrical_power_kw(flow_m3s, h_net, 0.70), 2), "Turbin generik (perlu studi lanjut)"
    fin = lcoe(power, tariff_rp_kwh=tariff)
    return {"head_kotor_m": head_m, "head_efektif_m": round(h_net, 2), "kehilangan_head_m": round(hf, 2),
            "debit_m3s": flow_m3s, "daya_hidrolik_kw": round(hydraulic_power_kw(flow_m3s, h_net), 2),
            "turbin_terpilih": name, "efisiensi": eff, "daya_listrik_kw": round(power, 2),
            "energi_tahunan_kwh": fin["annual_kwh"], "lcoe_rp_kwh": fin["lcoe_rp_kwh"],
            "capex_rp": fin["capex_rp"], "payback_tahun": fin["payback_years"], "alternatif_turbin": [t["name"] for t in turbines]}


def main():
    ap = argparse.ArgumentParser(description="Kalkulator Mikrohidro Desa")
    ap.add_argument("--head", type=float, default=25.0, help="head kotor (m)")
    ap.add_argument("--flow", type=float, default=0.45, help="debit andalan (m3/s)")
    ap.add_argument("--penstock", type=float, default=60.0, help="panjang pipa pesat (m)")
    ap.add_argument("--diameter", type=float, default=0.5, help="diameter pipa pesat (m)")
    ap.add_argument("--tariff", type=float, default=1500.0, help="tarif listrik pembanding (Rp/kWh)")
    args = ap.parse_args()
    res = run(args.head, args.flow, args.penstock, args.diameter, args.tariff)
    for k, v in res.items():
        print(f"{k:20s}: {v}")


if __name__ == "__main__":
    main()
