# Asset sources and lookup

按 [任务范围](../SKILL.md#task-scope) 处理需要新增或替换的素材。局部替换沿用原图所承担的解释任务，成套模板按 [模板选型](template-selection.md) 处理。

## Scene to material

从现有正文与原材料确定每张图支持的说明、关系或判断，以及真实证据/示意用途、需同时看到的内容与独立编辑/运动对象；不另设问卷或素材数量指标。没有配图需求时不为占位取材。下载或生图前按 [效果关系](implementation-and-checks.md#choose-the-effect-from-the-explanation) 确认图层，素材到位后 [共同修订正文与构图](research-explanation.md#copy-and-asset-iteration)。

以下边界适用于所有途径：

- 真实截图、观测、项目设备与结果必须有对应源材料；保留身份、版本/日期、单位和时空对应。参考照片、旧项目截图和概念插画不转为本次实测证据，示意/现代重构不证明真实部署或历史状态，缺失状态不为动画流畅而编造。
- 约定独立编辑/运动的组件、标签、连接与数据保持 [原生编辑粒度](implementation-and-checks.md#template-and-object-editing)。照片、位图、矢量导出和媒体预览本身不证明组件可编辑，也不能替代所需 PPT 原生动作。

## Choose reuse, search, drawing, or generation

1. **先找现有素材。** 查看用户给的图、相关旧稿、论文、手册、项目目录和已有素材库。按本页需要裁切、提取或复用合适原件。[复用方法](#reuse-local-and-connected-material)
2. **现有素材没有合适的，再联网找。** 用对象名、型号、要说明的关系和需要的视角搜图。用户给过的相关网站是起点，也按对象查原作者、厂商、论文附图、专业图库和其他合适来源。打开原件，选技术内容准确、许可可用，且放进本页构图仍清晰好看的素材。[检索方法](#search-and-inspect) · [来源举例](source-catalog.md)
3. **前两步都找不到合适素材时，调用生图。** 场景插画和技术示意按实际版位、画幅、视角、色调和留白调用 ImageGen 等图像生成工具。真实截图、设备证据和实测数据来自对应原件。[生图方法](#generate-assets-for-the-slide)

确定配图后，在现有素材记录中记下原链接、源文件位置或生成提示词。[素材记录](#keep-selected-assets-reusable)

| 需要表达的内容 | 选用途径与区别 |
| --- | --- |
| 项目证据、实际操作状态 | 复用实际记录、截图、设备图或数据；操作图保留控件、反馈与未变上下文。 |
| 真实对象、作品、历史场景 | 查原作者、厂商、持有机构或适合图库的原件，核对具体对象和时间/地点；保留总览与细节的对应。 |
| 连接、过程、空间关系 | 先找能看清关键部件和连接的原图、可编辑图或专业图解。用 PPT 原生对象叠加标注、引线和需要独立编辑或运动的部件，按源材料表达真实关系。 |
| 数据图表、公式、精确几何 | 优先复用对应数据、原图或可编辑源文件。需要新作时按真实数值、公式和尺度制作可编辑图表、公式或精确图形。 |
| 概念场景、氛围、前景插画 | 在现有素材和网上寻找与本页视角、构图和整稿风格相符的图。两处都无合适素材时，用图像生成工具按实际版位制作。 |
| 版式与成组视觉设计 | 沿用模板或适合的设计参考；用本次内容转译关系，工具与导出能力按下文核实。 |

## Subject-led visual design

构图、主次、卡片取舍和字体/间距统一按 [版式规则](layout-and-style.md)。素材匹配既定色温、对比、视角与密度，图标使用一致系列，重复对象保持外观身份。按分镜准备分离的背景、前景与原生标注/连接；截图可聚焦裁切或总览加放大，但保留影响解释的警告、控件、标签和上下文。

### Visual quality and image replacement

把候选图按计划比例放进页面。裁切时放大主体，把文字留在干净区域。同一组图尽量采用同一视角、光线、背景和标注风格。设备页用整机图建立位置，只放大正在讲的部件。机制页让连线落到具体部件或信号节点，内部连接可用剖视或原始结构图讲清。

例如讲风机的霍尔信号时，先从项目旧稿或设备原件找能看清风机与传感器位置的图。缺图时按设备型号与部件名找厂商手册或专业剖视图。两处都无合适的示意素材时，可生一张干净的无字教学插画。主图突出风机与传感器，信号方向和标签由 PPT 原生对象添加，对应材料里实际讲到的关系。

用户要求“论文级”“顶刊水平”的科研图时，先写明观众应能看出哪项关系。数据比较可以让同一输入、基准、局部窗口在各面板对齐。机制图可追踪同一个变量在操作前后的状态。设备图优先用原件，以直接标名或原图与说明同号对应定位功能。版式参考不足时，实际查看与这个问题相近的论文原图，借鉴面板关系、线型和标注层级。在投影尺寸核对该关系是否清楚，详细[科学图表规则](implementation-and-checks.md#scientific-charts)按需使用。概念插画用于场景，读数和连接关系来自数据、设计或可核实的原件。

按需参照 [产品](worked-examples.md#product-introduction-with-editable-motion)、[操作](worked-examples.md#procedure-training-with-native-interface-states)、[比较](worked-examples.md#comparison-with-supplied-data)、[多模型](worked-examples.md#comparing-related-models-on-one-slide) 或 [混合页](research-and-revision-examples.md#revising-a-mixed-technical-page)；只迁移方法。

## Reuse local and connected material

按对象名、别名、图注与现有索引查找用户提供文件及相关项目目录，不遍历无关个人目录。已有合适原件不重复下载/生成；提取前核对版本与用途，按下表保留各格式特有关系，来源身份统一记入 [素材记录](#keep-selected-assets-reusable)。

| 来源格式 | 提取与保留要点 |
| --- | --- |
| PPT | 查看相关页及邻页；需要原生结构时复制原页/对象。图片按 slide/object 的关系定位 `ppt/media/`，不能按媒体文件名推断页序或裁切。保留裁切、标签、分组、图表数据与动画依赖，不把原生对象截图替代。 |
| DOCX / PDF | 先定位图注及页/图号；DOCX 按文档关系取 `word/media/`。PDF 优先提取原图/矢量，提取会丢组合含义时用页面裁切；保留图注、单位与必要上下文。 |
| 表格、绘图、SVG、Visio、设计源文件 | 优先复用数据、图表或原生对象，检查字体、链接资源与数据依赖。`xl/media/` 内图片不是完整图表，图表还需数据和关系。用现有格式工具提取并核对实际编辑粒度。 |
| 图片/素材目录 | 从现有索引或来源笔记取选定原件与实际使用图层，保留透明度，保护源文件。 |

本地不足且已连接服务直接适用时再查素材库，按当前工具契约及对应 Skill 使用；“能搜索/看到设计”不等于已授权素材、可导出或可访问整个库。

## Choose sources by purpose

从对象、作品、过程、场所或数据的创作者、持有者、发布机构定位原件；不因题材未在示例中出现就限于熟悉但无关的网站。按需查看 [来源类型](source-catalog.md#choose-sources-by-purpose)。

### Example starting points

按缺口选读 [常用入口](source-catalog.md#example-starting-points)。

### Additional asset libraries

补充素材库的用途、格式与特有许可见 [来源目录](source-catalog.md#additional-asset-libraries)。

## Content methods and complete-talk examples

具体设计/讲解问题需要参考时选读 [方法与完整案例](source-catalog.md#content-methods-and-complete-talk-examples)，已有合适参考不另搜。

### Adapt design references

查看少量相关作品的实际画面与必要邻页，借鉴动作先看实际运动；在现有笔记记链接、借鉴点与适用页。把有用的层级、比例、配色、裁切或注意力转移转为本次内容，按中文密度、演示比例和观看距离调整，保留关键子组差异与比较条件。不照搬原案例事实、网页/海报小字或固定叙事，不重选已确认方向。

执行 [版式](layout-and-style.md)、[图表](implementation-and-checks.md#scientific-charts) 和 [制作核对](implementation-and-checks.md#minimum-production-confirmation) 的相应规则，不增一轮审批/检查；仅借鉴规律不下载整套作品，直接复用图片、字体、代码则检查许可。

## Search and inspect

1. **定向找原件。** 用对象名、型号或作品标识，加上解释用途、需要的视角或格式形成查询。相关网站可用 `site:` 定向查找，再按需要扩展到其他原始来源。用可用检索或用户指定的浏览器找原始页面，需要比较视角时用图像搜索。未知截图按标题、图注、署名或独特主体追溯，有反向搜图工具时可用它找原件。
2. **取得对应文件。** 打开原始页面和实际图/可用预览，缩略图与搜索摘要不能作为最终素材、事实或许可依据。论文跟到补充材料/原图/仓库，馆藏跟到条目及下载，仓库只查看所需文件、README 和许可，不默认整库克隆。不能为看图运行仓库脚本；确需执行已授权绘图代码时按项目实现与验证要求处理。
3. **按 PPT 版位选图。** 看主体、构图、色调和模板是否相配，试裁切后仍能认清关键细节和标记。按用途取原分辨率图片、透明图、矢量或可编辑源文件，保留所需图层、轴、单位、条件与署名。找到可用且上屏合适的原件即可定稿。
4. **按缺口换出处。** 找到的图主体、比例或细节不合适时，按具体缺口调整查询，尝试对应的原始发布者或其他来源。仍无合适素材时按[生图方法](#generate-assets-for-the-slide)制作可用的插画或示意。真实证据缺失时继续查对应来源，说明缺少的是哪项记录。

## Keep selected assets reusable

更新现有素材索引/笔记，不新建并行台账或登记所有淘汰候选。对选定素材紧凑记录：主体/有用别名、项目内路径、原 URL 或源文件及页/对象/图号、创作者与许可/署名、证据或示意身份、编辑粒度、必要图层/数据依赖、用于哪页；生图另记最终提示词、工具及参考图身份。替换时更新同一条记录。

保存原件及实际使用/后续编辑所需衍生文件，更新 PPT 引用并在格式支持时嵌入使用的媒体；不依赖生成工具临时目录或临时 URL。选材时的图像检查不扩大成稿审阅范围。

## Generate assets for the slide

现有素材和网络来源均无合适图片时，由制作方调用当前环境提供的 ImageGen 或其他可用图像生成工具，按工具的参考图、透明背景和文件交付方式制作实际配图。工具不可用时说明缺口并继续处理可完成的页面。

从计划页面写提示词：主体与解释用途、既定风格/色彩、视角/比例、文字留白、必须保留的关系及独立图层。原生标签由 PPT 添加时要求图中无文字；不增无关道具、虚构细节或装饰数字。背景留出叠加空间，移动前景单独生成并保留真实 alpha；需要独立连接/运动的组件不能合成一张平图。

系列图使用已确认图作外观和身份参考，按实际版位生成变体与图层。把结果放进计划中的构图，针对突兀的色调、遮挡主体的裁切、虚构细节或意外文字修正后 [保存记录](#keep-selected-assets-reusable)。需独立运动的前景可参考 [独立图层场景](worked-examples.md#conceptual-scene-with-separate-layers)。

## Tools and delivery surface

工具选择及导入、原生编辑、动画能力统一按 [工作界面](implementation-and-checks.md#choose-the-working-surface) 核实，遵守用户指定工具与交付形式。Figma、网页和视频导出不自动保留所需 PPT 对象/效果；Figma 路线参照 [官方导出说明](https://help.figma.com/hc/en-us/articles/24848334599447-Export-from-Figma-Slides) 与实际文件。图表、截图或结构图足够时不补装饰图片。

## License and provenance check

直接复用前核对原条目/文件的现行许可、授权与修改要求，记录在现有素材笔记。需要可见署名时保留在页面，只有符合实际要求时才能放备注；免费可下载、搜索过滤条件或公开仓库不等于已获使用许可。各来源特殊条件见目录，仓库内图片/字体仍按各文件条款核实。

仅在选用对应来源时查：[Commons](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia)、[Openverse](https://openverse.org/about)、[Unsplash](https://unsplash.com/license)、[Pexels](https://www.pexels.com/license/)、[Lucide](https://lucide.dev/license)、[Servier](https://smart.servier.com/terms-of-use/)。

在已有授权内取材。遇到访问或许可限制时，查找其他适用来源，再按 [取材顺序](#choose-reuse-search-drawing-or-generation) 处理素材缺口。
