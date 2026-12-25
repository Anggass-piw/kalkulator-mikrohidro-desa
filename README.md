# kalkulator-mikrohidro-desa

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Energi%20%26%20Air-F59E0B?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Kalkulator PLTMH desa: head efektif dengan kerugian pipa pesat, daya hidrolik/listrik, pemilihan turbin dari spesifikasi, estimasi LCOE dan payback, plus CLI.

![Preview kalkulator-mikrohidro-desa](assets/preview.png)

## Struktur Proyek

```
kalkulator-mikrohidro-desa/
├── .gitignore
├── requirements.txt
├── data/
│   ├── turbine_specs.json
├── src/
│   ├── cli.py
│   ├── head_flow_power.py
│   ├── lcoe_estimator.py
│   ├── turbine_selector.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/cli.py --head 25 --flow 0.45
python src/lcoe_estimator.py
```

Spesifikasi turbin contoh ada di `data/turbine_specs.json`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
