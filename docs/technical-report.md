# 技术报告：MOSFET 参数提取（合成数据）

- **范围**：MOSFET 参数提取工具链（合成数据演示）。
- **模型级别**：`synthetic`（长沟道平方律 + 已知串联电阻 + 噪声）；无实测、无未授权原始数据。
- **复现**：`python extract.py` → `results/`；`python -m pytest -q`。

---

## 1. 模型

### 1.1 饱和区迁移率与阈值电压

长沟道饱和区平方律：

\[
I_d=\frac{1}{2}\mu C_{\mathrm{ox}}\frac{W}{L}(V_{gs}-V_{th})^2(1+\lambda V_{ds})
\]

对 `sqrt(Id)` 与 `Vgs` 线性拟合：

\[
\sqrt{I_d}=aV_{gs}+b
\]

\[
V_{th}=-\frac{b}{a},\qquad
\mu=\frac{2a^2}{C_{\mathrm{ox}}(W/L)(1+\lambda V_{ds})}
\]

### 1.2 开关比

\[
\mathrm{on/off}=\frac{I_d(V_{gs}=3\,\mathrm{V})}{I_d(V_{gs}=0\,\mathrm{V})}
\]

固定 `Vds`；本演示用合成饱和曲线。

### 1.3 接触电阻趋势

线性区：

\[
R_{\mathrm{tot}}=\frac{V_{ds}}{I_d}=R_c+\frac{L}{W\mu C_{\mathrm{ox}}}\frac{1}{V_{gs}-V_{th}}
\]

对每个 `Vgs` 从 `Vds–Id` 斜率得到 `R_tot`，再对 `1/(Vgs−Vth)` 线性拟合；截距为 `R_c` 估计。

---

## 2. 合成数据与结果

合成参数：`μ = 20 cm²/(V·s)`、`Vth = 0.7 V`、`Rc = 200 kΩ`、`Cox = 3.45e-4 F/m²`、`W/L = 142/248 µm`；饱和噪声 0.5%，线性噪声 0.1%。

| 参数 | 注入 | 回收 | 误差 |
|---|---:|---:|---:|
| μ (cm²/V·s) | 20.0 | 20.052 | 0.26% |
| V_th (V) | 0.70 | 0.7015 | 1.5 mV |
| R_c (Ω) | 200,000 | 201,187 | 0.6% |
| on/off | 1.109e6（模型） | 1.109e6 | — |

原始输出：`results/extraction.json`、`saturation_fit.csv`、`r_vs_overdrive.csv`。

---

## 3. 验证

`test_extract.py`（4 项）：

- 迁移率与阈值电压回收在 2% / 20 mV 内；
- 接触电阻回收在 10% 内，斜率与解析值在 5% 内；
- 开关比与模型在 5% 内；
- 无噪声极限情形一致性。

CI（`.github/workflows/ci.yml`）运行 Ruff、`extract.py` 和 pytest，并上传 `results/`。

---

## 4. 局限

1. 理想长沟道平方律；没有短沟道、DIBL、亚阈值摆幅、迁移率退化。
2. `Rc` 是 `1/(Vgs−Vth) → 0` 的外推截距，只有在 `Rc` 高于噪声/接触电阻可分辨时才稳。
3. 演示用 `Rc = 200 kΩ`、0.1% 线性噪声；`20 kΩ` + 0.5% 噪声不可稳定回收（开发中验证过）。
4. 没有 TLM/传输线法去嵌；串联电阻模型是集总的。
5. 合成数据只验证方法自洽，不对任何真实器件下结论。
6. 不含未授权原始数据；不得把本仓库数字写成实测数据。

---

## 5. 参考

1. S. M. Sze and K. K. Ng, *Physics of Semiconductor Devices*, 3rd ed., Wiley, 2007.
2. D. K. Schroder, *Semiconductor Material and Device Characterization*, 3rd ed., Wiley, 2006.
