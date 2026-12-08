# Experiments（实验轨道）

仓库按论文复现路线分轨，避免物理模型、材料体系与仿真目标混淆。

| 轨道 | 论文 | 状态 |
| --- | --- | --- |
| [l01_huang_2023/](l01_huang_2023/README.md) | Huang et al. 2023（Nat. Nanotechnol.）：PMMA/Si₃N₄ qBIC 漏波超表面 | case_001 完成；下一动作 case_002 元胞库 |
| [l02_guo_2020/](l02_guo_2020/README.md) | Guo et al. 2020（Sci. Adv.）：Si 波导 Au/SiO₂/Au meta-atom | 45° 偏转已接受；metalens 待复现 |
| [ref_taillaert_2006/](ref_taillaert_2006/README.md) | Taillaert et al. 2006（Jpn. J. Appl. Phys.）：光栅耦合器 2D 模型（**参考轨道**，2026-09-08 师兄提供） | 模型就位待核对参数 |
| [ref_ansys_fdtd_metalens_660nm/](ref_ansys_fdtd_metalens_660nm/README.md) | Ansys 小口径圆柱超透镜（参考案例） | 本机整片 FDTD 完成，焦点距柱顶 76.87 μm |
| [1550nm_vortex_interferometry/](1550nm_vortex_interferometry/README.md) | 透射超透镜的涡旋相位表征 | Zemax 迈克尔逊几何追迹与理想单模双叉验证 |

每个轨道内：`README.md` 记录轨道状态与下一动作；结果目录附带 `run_manifest.json` 作为复现证据链。
