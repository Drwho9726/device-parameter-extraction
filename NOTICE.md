# 第三方组件与文献说明

本仓库自有代码以 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)（`LicenseRef-MITNC-1.0`）发布。以下组件不随仓库打包，由用户安装。

## 运行依赖

| 组件 | 用途 | 许可证 | 链接 |
|---|---|---|---|
| NumPy | 合成数据、拟合与数组运算 | BSD-3-Clause | https://numpy.org/ |
| pytest | 单元测试 | MIT | https://pytest.org/ |
| Ruff | 静态检查 | MIT | https://docs.astral.sh/ruff/ |

## 公式与文献

代码为独立实现，未复制第三方源码。模型来自标准半导体器件教材：

- S. M. Sze and K. K. Ng, *Physics of Semiconductor Devices*, 3rd ed., Wiley, 2007.
- D. K. Schroder, *Semiconductor Material and Device Characterization*, 3rd ed., Wiley, 2006.

## 数据

- 演示数据为**合成数据**（长沟道平方律 + 已知串联电阻 + 噪声）。
- 不含毕设原始数据、导师数据、实测 I-V 曲线或个人数据。
- 所有结果由 `extract.py` 生成，标注 `synthetic`。

## 商标

文中出现的产品与机构名称仅用于技术说明，商标归各自权利人所有。本项目与任何厂商无关联。
