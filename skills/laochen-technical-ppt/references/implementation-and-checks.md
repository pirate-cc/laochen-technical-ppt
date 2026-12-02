# 制作可编辑 PowerPoint

## Choose the working surface

按用户指定的应用、文件位置或既有约定制作。改稿沿用原文档，实时 PowerPoint 任务使用正在打开的演示文稿。新稿没有指定目的地时，用本地可编辑 `.pptx`。按本次实际需要试用工具的模板导入、原对象编辑、图表数据和原生动画功能。从设计工具导入时，打开导出文件确认这些对象与效果。[Figma Slides 导出说明](https://help.figma.com/hc/en-us/articles/24848334599447-Export-from-Figma-Slides)

## Working without a template

指定稿或个人模板按[模板入口](template-selection.md#personal-default-template)取工作副本。本次要求原创、或没有可用的合适模板时，以一张代表性内容页定下中文字体层级、色彩、页边距、裁图与标注样式，再展开到全稿。[稿内样式参数](layout-and-style.md#establish-reusable-deck-parameters)

## Template and object editing

- **复制合适的模板页。** 保留母版、版式、背景、页脚、标识与页面比例。按对象名称、占位符角色或稳定标识找到目标，让本稿的标题、导航和正文落在对应位置。
- **按编辑需要选对象。** 文字用文本框，表格可逐格改，图表可改数据。技术图中需要调位置、改名或独立运动的部件、连接与标签各有对应对象。保留科研图约定交付的数据或绘图源文件。
- **改文字时留住格式。** 尽量在原有段落及文字片段上替换，保留项目符号、缩进、超链接、局部强调和主题继承。`python-pptx` 的 `TextFrame.text` 会清空并重建段落，整段赋值时要恢复原格式。[TextFrame.text 实现](https://github.com/scanny/python-pptx/blob/278b47b1dedd5b46ee84c286e77cdfb0bf4594be/src/pptx/text/text.py#L172-L178)
- **改图表时同步数据。** 将系列、分类、范围引用和缓存与嵌入工作簿一起更新，核对公式和原始数据。`Chart.replace_data` 同时改写图表 XML 和工作簿。[Chart.replace_data 实现](https://github.com/scanny/python-pptx/blob/278b47b1dedd5b46ee84c286e77cdfb0bf4594be/src/pptx/chart/chart.py)

## Chinese text fitting and fonts

用实际中文、西文和数学字体排版，把字重、框宽、内边距和行段距计入可用空间。放映尺寸下看标点、上下标、符号和换行，尤其留意短词被拆开、数值与单位分行、缺字触发字体替换。先改栏宽、图例位置或段落结构，再调字号。[中文断行实例](layout-and-style.md#compose-for-the-first-look)

自动适配有工具差异。PptxGenJS 的部分 shrink/resize 行为要在编辑文字或调整形状时才触发。`python-pptx` 的断行估算按空白分词，长中文句应看保存稿的实际渲染。交付后还要续写时，核实目标机字体。许可与应用支持时可嵌入完整字符集，仅嵌入已用字符会限制新增文字。[PptxGenJS 适配说明](https://github.com/gitbrent/PptxGenJS/blob/3c9ec1b687c174952166f6a34b5e87ebf69fa469/src/core-interfaces.ts#L1007-L1010) · [python-pptx 断行实现](https://github.com/scanny/python-pptx/blob/278b47b1dedd5b46ee84c286e77cdfb0bf4594be/src/pptx/text/layout.py#L237-L248) · [PowerPoint 字体嵌入](https://support.microsoft.com/en-us/office/fonts/benefits-of-embedding-custom-fonts)

## Scientific charts

| 图上需要看出什么 | 实际做法 |
| --- | --- |
| 比较、趋势或分布 | 保留原值、基线、单位、变换和真实时间顺序。可比较的面板对齐标尺，把关键差额标在数据旁。少量系列直接标名，多面板共用编码时用同一图例。 |
| 类别、大小或偏离参照 | 类别用可区分的颜色与线型，有序量用连续色阶，正负偏差围绕参照值设色。同一对象跨页维持身份。 |
| 不确定性 | 按原始定义标清 SD、SE 或指定水平的置信区间、可信区间，并交代相关的样本量与重复单位。 |
| 论文原图或装置图 | 保留对照、坐标、色标和条件。密集图放大有关面板，必要时用总览引向局部。需重绘数值时取源数据。硬件图直接标名，或用同号把部件和功能说明对应起来。 |
| 仿真视图 | 对齐工况、视角、尺度和裁切，留下变量、单位、色标和相关几何。讲网格、接触或离散化可靠性时显示相应网格。 |

从正文里挑一句判断，在图上指出支持它的区间、部件或状态。若放映时找不到，扩大该处或把标记移到证据旁。[色标](https://clauswilke.com/dataviz/color-basics.html) · [序列标注](https://clauswilke.com/dataviz/time-series.html) · [不确定性](https://clauswilke.com/dataviz/visualizing-uncertainty.html) · [科研图面板](https://research-figure-guide.nature.com/figures/building-and-exporting-figure-panels/)

## Progressive explanation and animation

新建或整体重做的讲演稿，封面、章节页、内容页和结束页各有页内原生动画。局部改稿处理受影响的对象和效果，新增页按其用途制作。静态、打印和阅读页直接展示完整信息。

按讲解顺序安排点击。方法链先给来源，下一次点击让下游步骤、入箭头和对应句子一起出现。数据页先给坐标、单位和工况，再同步显示区间标记与解释，留住下一步要用的参照。纯文字页可以按完整意思出现或强调。拆分素材前先明确移动对象、固定参照、转轴和起止状态。[连续方法链](research-explanation.md#cumulative-method-chain) · [复杂图证定位](research-explanation.md#locating-evidence-during-explanation)

## Native animation

先定对象名称、层级与阅读顺序，再向交付文件写入原生效果。重新组合可能移除既有效果，重新排序会影响遮挡。在 Windows PowerPoint 自动化中，可用 `TimeLine.MainSequence.AddEffect` 添加效果。同一点击的图、引线、文字用 With Previous 或 After Previous 协调，下一实质步骤留给讲者点击。简单淡入可从 0.3–0.5 秒试起，路径的时长、延迟与重复按动作调整。[PowerPoint AddEffect](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.sequence.addeffect)

### Choose the effect from the explanation

| 要讲的关系 | 原生做法 |
| --- | --- |
| 封面、换章或收束 | 标题和主图协调入场，结束页也可只强调最后一个判断，停在完整可读的状态。 |
| 照片上的观察、单个部件 | 让本句解释与部件的标记或入箭头一起出现，保留定位所需的整机和上一步。 |
| 界面或操作反馈 | 用真实截图对齐两个状态，或切换对应原生控件。突出触发位置和反馈，周围界面稳定。[操作页实例](worked-examples.md#procedure-training-with-native-interface-states) |
| 路径与流向 | 沿真实连接方向用擦除效果展开线段，也可让标记沿路径移动。到达前让目的节点可见，实测传输时间按源数据标。 |
| 转动、振动或往复机构 | 让部件围绕固定轴旋转，或相对平衡位置做短运动路径，留住固定参照，动作结束时稳定。[产品动态实例](worked-examples.md#product-introduction-with-editable-motion) |
| 整体与局部 | 强调原图区域并放大对应部件，也可在已计划的相邻页间用平滑切换保持身份。 |
| 两次测量或前后状态 | 对齐真实端点、坐标和单位，点击切换或并列显示实际观测面板。 |
| 已知几何变化 | 在起止位置、尺寸或角度间做原生移动、缩放、旋转，或在原计划的相邻页间使用 Morph。 |

**平滑切换（Morph）。** 在相邻页给对应对象设置相同且唯一的 `!!` 前缀名称，改变终点位置、尺寸或旋转，再设置平滑切换。图表比较使用真实图表状态或面板，页内讲解仍编排对象动作。[Microsoft Morph 指南](https://support.microsoft.com/en-us/powerpoint/morph-transition-tips-and-tricks)

**连续机制。** 约定交付允许视频时，可按方程和参数用 Manim 渲染连续运动，嵌入片段并交绘制源文件。需要在 PPT 里修改或运动的标签、关系与组件保留为原生对象。[Manim](https://github.com/ManimCommunity/manim)

### Requested animation review

在目标应用或兼容的放映环境里按真实顺序点击，查看目标对象、触发、延迟、覆盖和终态。含交互触发的页同时检查主序列与交互序列。用户要求排练计时时，按讲解、停顿与换页节奏实讲一遍，需要手动翻页的稿子保留讲者控制。[排练计时](https://support.microsoft.com/en-us/powerpoint/training/rehearse-and-time-the-delivery-of-a-presentation)

## Accessibility

分发、教学和阅读稿使用有意义的页题、顺着论述的阅读顺序和简明的替代文字，纯装饰对象标为装饰。类别除颜色外再用文字、线型或形状区分。尤其要看照片上的字、细线和选中状态。可参考 WCAG 对比度，普通文字 4.5∶1，大字及必要图形通常 3∶1，并按实际投影尺寸检查。需要无障碍审阅时使用目标应用的检查器并查看实际页面。[PowerPoint 无障碍](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities) · [阅读顺序与分组](https://support.microsoft.com/en-us/powerpoint/make-slides-easier-to-read-by-using-the-reading-order-pane) · [WCAG 文字](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) · [WCAG 图形](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)

## When to use checks

整稿看全稿，局部修改看相关页及被工具重写的共用资源。审阅给出具体位置、依据和改法，任务包含修复时验证改动处。按交付用途选择下面的操作。

## Minimum production confirmation

| 打开保存稿后做什么 | 看哪些细节 |
| --- | --- |
| 顺着页序读 | 依据演示文稿的页序和文件关系确认页数与顺序。连读首张内容页、章末与下章开头、末页，听一遍判断和转折。交接排查的末页要能用实际记录区分查向。[排查实例](research-explanation.md#diagnostic-follow-up) |
| 按实际观看尺寸渲染 | 看裁切后主体和标注是否清楚，中文是否断在词中间，数字与单位是否分家。用图中一处证据印证可见正文里的判断。 |
| 检查可编辑内容与依赖 | 打开相关文字、表格或图表数据，核对原数、工作簿、引用、所需字体和嵌入媒体。约定试改或离线使用时，在副本中实际改值或离线打开。 |
| 播放讲演页 | 按点击从入场走到终态，留意中间一步有无遮挡、缺参照或图文错拍。新建或重做讲演稿覆盖每页，局部修改覆盖受影响的序列。 |

### Check status and exceptions

交付时说清实际看过什么。只能检查效果配置、缺少播放环境时，指出待核实的页面和效果。用户明确接手某项检查时，沿用约定分工。

## Delivery and optional review

交一份约定位置的最新版及所需源文件，注明影响使用的字体或媒体依赖。另有 PDF、跨应用测试或离线使用要求时，再打开相应交付物验证。[局部修改与审阅实例](worked-examples.md#task-boundary-cases)
