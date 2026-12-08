# 文档中心

本目录只保存“人需要阅读的知识”。仿真输入放 `configs/`，可执行入口放 `scripts/`，运行数据放 `experiments/`，论文与阅读笔记放 `literature/`。

## 按任务进入

| 任务 | 首选入口 | 内容 |
| --- | --- | --- |
| 接手项目 | [AI 接手指南](guides/AI_接手指南.md) | 当前状态、工作约定、下一动作 |
| 选择版图路线 / 交接 AI | [工作流总览](guides/版图生成工作流.md) · [接手提示词](guides/AI_版图工作流接手提示词.md) | 两条已实现入口、相位库合同、外部示例与待实现边界 |
| **改文档并推送** | [AI 文档更新与推送工作流](guides/AI_文档更新与推送工作流.md) | 改哪几个文件、12 条口径自查、体检脚本、提交流程、SSH 443 回退、DoD 清单 |
| **入库文献并推送** | [文献入库技能](../.cursor/skills/literature-repo-intake/SKILL.md) | 识别论文 → 从远端领号 → 归档 PDF → 写笔记 → 一次批量同步索引 → 体检 → 提交推送（HTTPS 优先、SSH 回退、远端 SHA 核验） |
| 理解代码 | [架构说明](architecture.md) | config → design → backend → result 数据流 |
| 查历史选择 | [decisions/](decisions/README.md) | 带日期的决策、环境和工艺结论 |
| 跟进最新工艺研讨 | [2026-09-28 研讨纪要](reports/consultation/2026-09-28_片上光波导与超表面工艺研讨纪要.md) | MOT/光镊目标、Si/Si₃N₄与1064/852 nm路线、加工/仿真/测试待办与负责人 |
| 准备加工/设备咨询 | [EBL 与仿真设备咨询清单](reports/consultation/2026-09-14_EBL加工与仿真设备咨询问题清单.md) | 防充电、邻近效应、PMMA、写场拼接、软件许可与计算资源 |
| 查设计分析 | [reports/design/](reports/README.md#design设计分析) | 结构、参数和设计论证 |
| 查元胞形状与版图扩展 | [七类形状说明](reports/design/2026-10-14_超表面元胞形状分类与版图工作流扩展说明.md) | 基本轮廓、超胞组合、文献依据、原创示意图及工作流接口建议 |
| 查仿真结果 | [reports/simulation/](reports/README.md#simulation仿真与结果) | COMSOL 模型、结果与复现说明 |
| 表征 1550 nm 涡旋光 | [两套干涉光路](reports/fabrication/2026-12-08_1550nm涡旋超透镜干涉表征.md) · [Zemax AI 操作笔记](guides/AI_Zemax涡旋光干涉表征工作流.md) | 光路搭建、分束相位和迈克尔逊相干验证 |
| 查加工汇报 | [reports/fabrication/](reports/README.md#fabrication加工与汇报) | 工艺提纲、讲稿和汇报材料 |
| 查文献统计 | [reports/literature/](reports/README.md#literature文献分析) | 文献案例统计与专题汇总 |
| 查文献分类与编号 | [文献多维分类](../literature/多维分类索引.md) | 材料、波段、主题、用途和期刊级别的独立视图 |
| 查项目更新 | [更新日志](../CHANGELOG.md) | 只记录结构、口径与重要结果变化 |
| 生成 DXF 工程版图 | [blueprints 工作流](../blueprints/README.md) | 有限六角光子晶体三角空气孔版图、SEM 修正接口、DRC 与预览 |
| 生成圆柱 DXF/GDS | [metalens_blueprints 工作流](../metalens_blueprints/README.md) | 独立相位库选态、正方晶格轴上聚焦与工程预览 |
| 查 DXF 接入决策 | [2026-10-13 决策记录](decisions/2026-10-13_DXF版图工作流接入与类型标注.md) | 版图类型、目录边界、工程预览与生产版边界 |
| 新建仿真参数 | [仿真参数模板](templates/仿真参数模板.md) | 参数、边界、网格与验收项 |
| 查旧目录约定 | [archive/](archive/simulations-layout-v1.md) | 仅供追溯，不作为当前规范 |

## 文档边界

- `guides/`：告诉成员“如何进入和操作”。
- `decisions/`：记录“为何这样做”，结论不随报告改写而漂移。
- `reports/`：记录“分析和结果是什么”，并集中维护跨领域的待咨询事项。
- `templates/`：新任务可复制的固定结构。
- `archive/`：已废弃但仍需追溯的旧约定。

新增文档时先判断其回答的是“怎么做、为什么、结果是什么、以后复用什么”中的哪一个问题，再选择目录。
