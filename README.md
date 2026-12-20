# device-parameter-extraction

[![License: MITNC-1.0](https://img.shields.io/badge/License-MITNC--1.0-red.svg)](LICENSE)

MOSFET parameter extraction toolkit: saturation-fit mobility & threshold voltage, on/off ratio, contact-resistance trend. 器件参数提取工具链：饱和区拟合迁移率/阈值电压、开关比、接触电阻趋势。

MOSFET parameter extraction toolkit with reproducible synthetic demonstrations. 器件参数提取工具链，含可复现的合成数据演示；演示数据为合成数据，不包含实测器件数据。

## Methods / 方法

- Saturation: `sqrt(Id) = a·Vgs + b` → `Vth = −b/a`, `μ = 2a² / (C_ox·(W/L)·(1+λ·Vds))`.
- On/off: `Id(Vgs=3 V) / Id(Vgs=0 V)` at fixed Vds.
- Contact resistance: linear-region `R_tot = Vds/Id` per Vgs; fit `R_tot = Rc + [L/(W·μ·C_ox)]·1/(Vgs−Vth)`; intercept = Rc.

## Run / 运行

```bash
pip install numpy pytest
python extract.py    # writes results/extraction.json, saturation_fit.csv, r_vs_overdrive.csv
pytest -q
```

## Results (this run, synthetic) / 本次运行结果（合成数据）

| Parameter | Injected | Recovered | Error |
|---|---|---|---|
| μ (cm²/V·s) | 20.0 | 20.052 | 0.26% |
| V_th (V) | 0.70 | 0.7015 | 1.5 mV |
| R_c (Ω) | 200,000 | 201,187 | 0.6% |
| on/off | 1.109e6 (model) | 1.109e6 | — |

## Limitations / 局限

- Ideal long-channel square law; no short-channel, DIBL, or subthreshold slope extraction.
- Rc extraction is an extrapolation to `1/(Vgs−Vth)=0`: it is only well-conditioned when Rc is resolvable above measurement noise on R_tot (demo uses Rc=200 kΩ with 0.1% noise; a 20 kΩ Rc under 0.5% noise is NOT recoverable — demonstrated during development).
- No TLM/transfer-length de-embedding; series-resistance model is lumped.
- Synthetic demonstration only; no claim about any real device.

## License

[MIT + NO CLAUDE License (MITNC-1.0)](LICENSE) (`LicenseRef-MITNC-1.0`). Archive releases on Zenodo for a citable DOI (see `.zenodo.json`).

## Repository layout

```text
device-parameter-extraction/
├── extract.py
├── test_extract.py
├── results/
├── docs/
│   ├── SCOPE.md
│   └── technical-report.md
├── .github/workflows/ci.yml
├── LICENSE / NOTICE.md / CITATION.cff
└── pyproject.toml / requirements*.txt
```

See `docs/SCOPE.md` and `docs/technical-report.md`.
