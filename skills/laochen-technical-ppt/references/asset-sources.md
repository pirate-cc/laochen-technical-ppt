# 配图与素材来源

## Scene to material

先从正文里找出需要看图才能理解的那句话，再决定主图、视角和图层。

| 本页要讲什么 | 需要什么素材 |
| --- | --- |
| 项目设备、操作或实验结果 | 本项目的照片、真实界面状态、原始数据或图表。保留型号、版本、工况和单位等会改变判断的信息。 |
| 结构、机制、信号路径 | 能辨认部件和连接的结构图或剖视图。用 PPT 原生对象加引线、标签和要独立运动的部件。 |
| 实物、作品或历史场景 | 能追溯到创作者、厂商或馆藏条目的原件。用总览定位细节，必要时标明年代或示意性质。 |
| 数值、公式或精确几何 | 优先用对应数据和可编辑源文件，按真实数值、公式和尺度成图。 |
| 概念场景或氛围 | 与本页版位相合的插画或照片。独立运动的前景与背景分别取材。[动作与图层](implementation-and-checks.md#choose-the-effect-from-the-explanation) |

## Choose reuse, search, drawing, or generation

1. **先找现有素材。** 看用户给的原图、项目材料、旧稿和已有素材库。有合适原件就提取，在本页试裁。[按格式提取](#reuse-local-and-connected-material)
2. **现有素材没有合适的，再上网找。** 用对象名、型号、用途与视角定位原件。用户推荐的网站是起点，也可直接找原作者、厂商手册、论文附图、行业机构或其他相关来源。[检索与选图](#search-and-inspect) · [来源目录](source-catalog.md)
3. **两处都没有合适素材时，调用生图。** 用 ImageGen 等可用工具按实际构图生成场景插画或技术示意。需要说明本项目真实状态时，继续找对应的记录或数据，指出缺哪一项。[生图与分层](#generate-assets-for-the-slide)

### Visual quality and image replacement

把候选图裁进实际版面再选。设备占半页时，裁完还能认出连接器或传感器吗？放满版时，标题处有没有干净的留白？一组图片尽量统一视角、色温、背景和标注样式。主体太小、光向杂乱或关键细节在投影时糊成一团，就换更合适的图。科研对照图让各面板的基准、观察窗口和标尺对齐。[科研图表](implementation-and-checks.md#scientific-charts)

例如讲风机的霍尔信号，先在项目旧稿里找能同时看到风机和传感器的图。只有正面外观时，按型号和传感器名称找厂商手册的剖视图。两处都缺合适的教学示意时，生成一张能看清二者位置的无字插画。主图交代位置，信号方向和标签按原始资料用 PPT 箭头与文字补上。

## Reuse local and connected material

按对象名、别名、图注或项目索引定位原件，也可查已接入的素材库。

| 来源 | 取材做法 |
| --- | --- |
| PPT | 需要编辑或播放原对象时复制原页或对象。提取图片时，从所在页的对象关系找到 `ppt/media/` 中的文件，并核对原来的裁切、分组和标签。 |
| DOCX、PDF | 先定位页码、图号与图注。DOCX 按文档关系取 `word/media/`。PDF 优先取原图或矢量，多层叠成的图可从原页裁切，保留单位和必要图注。 |
| 表格、SVG、Visio 或设计稿 | 取数据、图表或源组件，带上字体、链接资源与数据依赖。Excel 图表由图表定义、工作表数据与文件关系组成，`xl/media/` 只存媒体。 |
| 图片与素材目录 | 取选定原件及实际用到的图层，保留原分辨率和透明通道。 |

## Search and inspect

比如试搜“设备型号 + 霍尔传感器 + 剖视图”，需要外文手册时用型号加 `Hall sensor cross section`。已知发布方可用 `site:`。只有旧截图时，从图注、署名或反向搜图追到原始页面。论文跟到附图或补充材料，藏品跟到具体条目。打开实际文件，查看清晰度、裁切和许可，再决定是否取用。[按用途找来源](source-catalog.md#choose-sources-by-purpose)

### Additional asset libraries

需要成组图标、透明图、三维素材或特定格式时，按资源类型查[补充素材库](source-catalog.md#additional-asset-libraries)。

## Content methods and complete-talk examples

需要研究别人如何布图或讲解时，查[设计方法与完整演讲](source-catalog.md#content-methods-and-complete-talk-examples)。

### Adapt design references

看参考作品中最贴近本页问题的一两页，取可用的构图关系。设备图可以借总览与局部的比例，比较图可以借对齐方式，讲演动作可以借视线从哪处移向哪处。用本稿的图、中文密度和放映尺寸重排。[构图实例](layout-and-style.md#compose-for-the-first-look)

## Generate assets for the slide

把主体、视角、画幅、光线、色调和文字位置写进提示词。例如“横幅技术插画，按参考剖视图呈现风机与霍尔传感器的位置。主体占右侧三分之二，柔和侧光勾出部件轮廓，浅灰背景，左侧留白，图中无文字”。标签和方向箭头留给 PPT。系列图沿用已选图的视角和光线。需要独立移动的前景单独生成透明图层。把结果放回页面看裁切、颜色和部件关系，调整影响讲解的细节。[前景与背景分层实例](worked-examples.md#conceptual-scene-with-separate-layers)

## Keep selected assets reusable

把原件与实际使用的图层放进项目目录，嵌入所用媒体。在现有笔记标出用于哪页、原链接或源文件及图号、作者和所需署名。生图记最终提示词、工具和参考图，方便补做同系列素材。

## License and provenance check

直接复用时，到所选条目核对使用、修改与署名条件。要求可见署名的放在页内。各库的格式和特有条款见[来源目录](source-catalog.md)。
