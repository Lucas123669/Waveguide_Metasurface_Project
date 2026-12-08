# Zemax 涡旋光干涉表征的 AI 操作笔记

> 2026-12-08 更新。记录一次 Windows 上 OpticStudio 2024 R1 Premium 的本机操作，覆盖 1550 nm 迈克尔逊光路的非序列建模、双臂追迹和相干探测。

[两套表征光路与文献](../reports/fabrication/2026-12-08_1550nm涡旋超透镜干涉表征.md) · [Zemax 模型、光源与结果](../../experiments/1550nm_vortex_interferometry/README.md)

## 模型与验收结果

- **完整几何模型**包括缩束组、理想透射超透镜、焦面、物镜、分束器、往返镜、筒镜和相机。近轴示例焦距依次为超透镜 6 mm、物镜 9 mm、筒镜 180 mm。逐臂追迹确认 A、B 都到达矩形探测器 11。
- **相干验证模型**把理想螺旋相位光束直接送入迈克尔逊。探测器 5 是等效相机面，尺寸 3.1 mm × 3.1 mm，采样 256 × 256。单臂入射均产生暗心亮环，双臂像心错位约 0.50 mm，合束相干辐照度出现双叉。数值按理想光源、元件与仿真坐标解释。
- 本次马赫–曾德成果为实验台架示意。上述两个本机运行的 Zemax 模型对应迈克尔逊。

## AI 操作顺序

1. 先识别版本、当前模型和窗口标题。另存新的工作文件，保留已有工程。能用 ZOS-API 时，以 API 批量建非序列对象、追迹和导出探测数据，以桌面窗口核验渲染和菜单选项。
2. 若独立 API 会话报告许可证无效，先检查桌面 OpticStudio 是否能正常打开，以及当前执行环境能否访问本机许可服务。必要时在 **编程 → 交互扩展** 确认窗口显示的实例号，用 `ConnectAsExtension(instance)` 连接对应窗口。上次在系统允许的本机执行环境中验证了许可和连接。
3. 在 **设置 → 非序列 3D 视图 → 设置** 勾选 **使用偏振** 和 **NSC 光线分裂**。检查分束点、两个返程和共同相机端。仅看到一条直通光线时，优先核对布局自身的分裂选项。
4. 在 **分析 → 光线追迹** 开启 **使用偏振** 和 **NSC 光线分裂**。每次先清空探测器，按 A 臂、B 臂、双臂各运行一次。可保存工作副本或临时阻断另一臂，完成后恢复双臂。先确认两臂独立的落点和相机上亮环的重叠，再读相干结果。
5. 在 **分析 → 探测器查看器 → 设置** 选择目标探测器。完整布局用 11，相干复现用 5。把 **显示数据** 从默认的非相干辐照度切到 **相干辐照度**，使用线性灰度或伪彩显示。图窗标题里的对象名称可自行填写，确认数据类型时看图的图例或页脚。
6. 导出单臂和双臂对照图，记录波长、像素、两像错位量、所用镀膜和偏振标志。桌面下拉列表难以定位时，可由 ZOS-API 配置 Detector Viewer 后回桌面核验可视图、数据类型及所选端口。

## 探测器读数与模型边界

- **非相干辐照度**显示功率叠加，适合看单臂暗心和两亮环的覆盖。**相干辐照度**由复振幅叠加得到，适合看明暗叉纹。**相干相位**在双臂条件下是合束场相位，读单束绕转可只开一臂。
- 相干验证使用 `I.50` 理想分束镀膜。探测器 5 的第 16 参数为 0，按几何相位构造相干图。光源通过极小的起点纵向位移编码方位相位。要比较真实镀膜的端口明暗，可在独立副本中使用实际镀膜或以 `IDEAL2` 定义复 (r,t)，并按检偏方向设置探测器的电场分量。
- 现有相干验证对应理想涡旋输入。完整几何模型对应会聚、收集和分束路径验证。实际纳米结构产生的模式谱以及样品聚焦效率，需要独立的模型或实验标定。

## 可复用的 AI 提示词

> 在本机 OpticStudio 打开一份已另存的 1550 nm 非序列模型。分别验证两臂到达目标相机端口，记录探测器编号与单臂落点。用带螺旋相位的理想输入跑单臂 A、单臂 B 和双臂，分别保存强度与相干辐照度，确认两处叉口与单臂暗心的位置关系。在桌面窗口核对三维光路及相干辐照度标题，并记录与真实样品、镀膜和偏振相关的模型假设。

## 官方资料

- [ZOS-API 分析输出类型](https://optics.ansys.com/hc/en-us/articles/42661804419603-Generating-a-list-of-output-data-types-for-each-analysis-in-the-ZOS-API)
- [OpticStudio 非序列干涉示例与相干辐照度](https://optics.ansys.com/hc/en-us/articles/42661750157075-How-to-model-an-Optical-Coherence-Tomography-system)
- [Detector Viewer 显示量](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v242/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Detector_Viewer.html) · [矩形探测器与偏振参数](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v242/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Detector_Rectangle_Object.html)
- [Source File 射线文件格式](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v242/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Source_File.html) · [IDEAL2 复振幅镀膜格式](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v242/en/OpticStudio_User_Guide/OpticStudio_Help/topics/The_IDEAL2_Data_Section.html)
