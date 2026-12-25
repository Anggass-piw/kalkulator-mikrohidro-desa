"""Pemilihan turbin mikrohidro yang sesuai rentang head dan debit."""
import json
from pathlib import Path
from head_flow_power import electrical_power_kw

ROOT = Path(__file__).resolve().parents[1]


def load_turbines(path=ROOT / "data/turbine_specs.json"):
    return json.loads(Path(path).read_text())["turbines"]


def select_turbines(head_m, flow_m3s, turbines=None):
    turbines = turbines or load_turbines()
    feasible = []
    for t in turbines:
        if t["min_head_m"] <= head_m <= t["max_head_m"] and t["min_flow_m3s"] <= flow_m3s <= t["max_flow_m3s"]:
            p = electrical_power_kw(flow_m3s, head_m, t["efficiency"])
            feasible.append({**t, "estimated_power_kw": round(p, 2),
                             "load_ratio": round(min(1.0, p / t["rated_kw"]), 2)})
    feasible.sort(key=lambda t: -t["estimated_power_kw"])
    return feasible


if __name__ == "__main__":
    for t in select_turbines(25, 0.45):
        print(t["name"], t["type"], "->", t["estimated_power_kw"], "kW")
