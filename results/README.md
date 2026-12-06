# Results

所有文件由 `python extract.py` 真实运行产出。

## 级别

- **synthetic**：长沟道平方律 + 已知串联电阻 + 噪声；无实测、无毕设原始数据。
- 参数注入值已知，回收误差见 `extraction.json`。
- 没有手工修改 CSV/JSON。

## 文件

| 文件 | 内容 |
|---|---|
| `extraction.json` | 注入/回收参数、误差与模型说明 |
| `saturation_fit.csv` | 饱和区 `Vgs / Id / sqrt(Id)` |
| `r_vs_overdrive.csv` | 线性区 `1/(Vgs−Vth)` 与 `R_tot` |
