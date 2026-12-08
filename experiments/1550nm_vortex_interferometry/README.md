# 1550 nm 透射式超透镜涡旋光干涉

[表征光路和文献](../../docs/reports/fabrication/2026-12-08_1550nm涡旋超透镜干涉表征.md) · [Zemax AI 操作与探测器说明](../../docs/guides/AI_Zemax涡旋光干涉表征工作流.md) · [运行记录](run_manifest.json)

## Zemax 输入文件

- [完整迈克尔逊几何模型](1550nm-Michelson-Transmission.zmx)。近轴透镜模拟照明、收集与同一相机端的两臂光线。
- [理想涡旋相干验证模型](1550nm-Michelson-Coherent-LG1.zmx)。包含等效涡旋输入、分束器、两面镜和探测器 5。两套模型使用 OpticStudio 数据目录中的标准 `Objects/Polygon Objects/SPLITTER.POB` 及默认镀膜库。

## 生成相干模型所需的光源

在仓库根目录运行下面的命令，需要 Python 和 NumPy。生成的 DAT 文件约 9.3 MB。

```text
python scripts/optics/generate_michelson_lg1_source.py
```

将生成的 `Codex_Michelson_1550_LG1_20261207.DAT` 放到本机 OpticStudio 数据目录的 `Objects/Sources/Source Files/`。载入相干模型后，启用偏振与 NSC 光线分裂，清空并追迹。在探测器 5 的查看器中选 **相干辐照度**。

## 2026-12-07 至 2026-12-08 的验证结果

![OpticStudio 的 A 臂、B 臂和合束相干辐照度](1550nm-Michelson-Zemax-Detector.png)

两臂单独运行时，各得到一个暗心亮环。两像的强度质心在相机面相距约 0.50 mm。合束相干图中央出现两个方向相反的叉口。图由本机 OpticStudio 探测器数据导出，采用各面板独立色阶。几何模型中的超透镜与物镜为近轴示例，相干模型使用理想单模输入。
